# holiday_ops.helpers.ho_sacks_helper runtime API

- Module: holiday_ops.helpers.ho_sacks_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:24Z
- Symbols: 217
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.ho_sacks_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "CrewBooksBonus", 
    "CurrentHOConstants", 
    "EMPTY_STRING", 
    "Event", 
    "EventManager", 
    "GuestsQuestsTokens", 
    "HOLootBoxOpenProcessor", 
    "HOSacksHelper", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISystemMessages", 
    "ItemsBonus", 
    "Quest", 
    "SACK_CATEGORY_TO_LEVEL", 
    "SackLootBox", 
    "SackOwnerConsts", 
    "SystemMessages", 
    "_DEFAULT_QUEST_COUNT", 
    "_SACK_QUEST_NAME", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "getHOSackOwnerConfig", 
    "getNonQuestBonuses", 
    "getSackOwnerLevel", 
    "getSackQuest", 
    "logging", 
    "sacksQuestsFilter", 
    "time_utils", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CrewBooksBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getItems", 
    "getLightViewModelData", 
    "getWrappedLootBoxesBonusList", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.EMPTY_STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.ho_sacks_helper.Event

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

### holiday_ops.helpers.ho_sacks_helper.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Event", 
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

### holiday_ops.helpers.ho_sacks_helper.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.EventManager"
}

### holiday_ops.helpers.ho_sacks_helper.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "guestName", 
      "actionType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOLootBoxOpenProcessor__customizationService", 
    "_HOLootBoxOpenProcessor__hoController", 
    "_HOLootBoxOpenProcessor__systemMessages", 
    "_errorHandler", 
    "_getAttachments", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor._getAttachments

- Kind: method
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor", 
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
    "filename": "holiday_ops/scripts/client/holiday_ops/processor.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_HOSacksHelper__addEventHandlers", 
    "_HOSacksHelper__buildLBoxBonusesInfo", 
    "_HOSacksHelper__buildSacksInfo", 
    "_HOSacksHelper__eventsCache", 
    "_HOSacksHelper__getSackLevel", 
    "_HOSacksHelper__getSackToOpen", 
    "_HOSacksHelper__itemsCache", 
    "_HOSacksHelper__lobbyContext", 
    "_HOSacksHelper__onServerSettingsChanged", 
    "_HOSacksHelper__onTokensChanged", 
    "_HOSacksHelper__parseAllSection", 
    "_HOSacksHelper__parseBonuses", 
    "_HOSacksHelper__parseGroupsSection", 
    "_HOSacksHelper__parseOneOfSection", 
    "_HOSacksHelper__removeEventHandlers", 
    "_HOSacksHelper__requestLootBoxOpen", 
    "_HOSacksHelper__systemMessages", 
    "_HOSacksHelper__tokenFilterFn", 
    "_HOSacksHelper__update", 
    "_HOSacksHelper__wrapToNyRandomResource", 
    "clear", 
    "getAllBoxes", 
    "getBoxBonusesInfo", 
    "getBoxPrices", 
    "getMissionsCompleted", 
    "getMissionsCountDown", 
    "getMissionsDescription", 
    "getMissionsTotal", 
    "onLobbyInited", 
    "onOpenBox"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__addEventHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__buildLBoxBonusesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__buildSacksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__getSackLevel

- Kind: method
- Signature: (cls, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__getSackToOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__onTokensChanged

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__parseAllSection

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__parseBonuses

- Kind: method
- Signature: (self, sack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sack"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__parseGroupsSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "isGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__parseOneOfSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "isGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__removeEventHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__requestLootBoxOpen

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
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

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__tokenFilterFn

- Kind: method
- Signature: (cls, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__wrapToNyRandomResource

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getAllBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getBoxBonusesInfo

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getBoxPrices

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getMissionsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getMissionsCountDown

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getMissionsDescription

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getMissionsTotal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.onLobbyInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.onOpenBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.HOSacksHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache"
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache"
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache"
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache"
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IEventsCache"
}

### holiday_ops.helpers.ho_sacks_helper.IItemsCache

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

### holiday_ops.helpers.ho_sacks_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IItemsCache"
}

### holiday_ops.helpers.ho_sacks_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_sacks_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_sacks_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IItemsCache"
}

### holiday_ops.helpers.ho_sacks_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_sacks_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IItemsCache", 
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

### holiday_ops.helpers.ho_sacks_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.IItemsCache"
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ISystemMessages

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

### holiday_ops.helpers.ho_sacks_helper.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ISystemMessages", 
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

### holiday_ops.helpers.ho_sacks_helper.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ISystemMessages", 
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

### holiday_ops.helpers.ho_sacks_helper.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ISystemMessages"
}

### holiday_ops.helpers.ho_sacks_helper.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ISystemMessages", 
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

### holiday_ops.helpers.ho_sacks_helper.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ISystemMessages", 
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

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ItemsBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus.makeItemTooltip

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ItemsBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.ItemsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.ItemsBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_Quest__checkGroupedCompletion", 
    "_Quest__getVehicleStyleBonuses", 
    "_Quest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusDecorator", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "eventsCache", 
    "getBonusCount", 
    "getBonuses", 
    "getChildren", 
    "getCompensation", 
    "getConditionsDescription", 
    "getGroupType", 
    "getParents", 
    "getParentsName", 
    "getProgressData", 
    "getProgressExpiryTime", 
    "getRawBonuses", 
    "getSuitableVehicles", 
    "getUserType", 
    "hasBonusType", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompensationPossible", 
    "isCompleted", 
    "isCompletedByGroup", 
    "itemsCache", 
    "linkedActions", 
    "lobbyContext", 
    "postBattleCond", 
    "postBattleInfo", 
    "preBattleCond", 
    "setChildren", 
    "setParents", 
    "setParentsName", 
    "shouldBeShown", 
    "showMissionAction", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.Quest._Quest__checkGroupedCompletion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "values", 
      "progress", 
      "bonusLimit", 
      "keyMaker"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest._Quest__getVehicleStyleBonuses

- Kind: method
- Signature: (vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest._bonusDecorator

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupByKey", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "bonusName", 
      "isCompensation", 
      "bonusData", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getConditionsDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getGroupType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getProgressExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getRawBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.hasBonusType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.isCompensationPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.isCompletedByGroup

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupByKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.linkedActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest"
}

### holiday_ops.helpers.ho_sacks_helper.Quest.postBattleInfo

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.setChildren

- Kind: method
- Signature: (self, children)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "children"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.setParents

- Kind: method
- Signature: (self, parents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parents"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.setParentsName

- Kind: method
- Signature: (self, parentsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentsName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.shouldBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.Quest.showMissionAction

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_sacks_helper.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.SackLootBox

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "LEVEL_1", 
    "LEVEL_2", 
    "LEVEL_3", 
    "LEVEL_4", 
    "LEVEL_5", 
    "TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_sacks_helper.SackOwnerConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CONFIG_NAME", 
    "LEVEL", 
    "LEVELS", 
    "LEVEL_BONUSES", 
    "LEVEL_LOOTBOX", 
    "LEVEL_PRICE", 
    "LEVEL_TOY", 
    "LEVEL_TOYS", 
    "LEVEL_TOY_ID", 
    "LEVEL_TOY_SLOT_ID", 
    "TOKEN_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_sacks_helper._DEFAULT_QUEST_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.helpers.ho_sacks_helper._SACK_QUEST_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.ho_sacks_helper._logger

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

### holiday_ops.helpers.ho_sacks_helper.adisp_process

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

### holiday_ops.helpers.ho_sacks_helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### holiday_ops.helpers.ho_sacks_helper.getHOSackOwnerConfig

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

### holiday_ops.helpers.ho_sacks_helper.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.getSackOwnerLevel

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

### holiday_ops.helpers.ho_sacks_helper.getSackQuest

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

### holiday_ops.helpers.ho_sacks_helper.sacksQuestsFilter

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quests"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_sacks_helper.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_sacks_helper.viewitems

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

### holiday_ops.helpers.ho_sacks_helper.viewvalues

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
    "first_line": 296, 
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

- holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.format (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.formattedList (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.getItems (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.CrewBooksBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.EventManager — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.EventManager.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.EventManager — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.EventManager.register (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.EventManager — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.Event — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Event.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor._getAttachments (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor._request (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor._successHandler (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOLootBoxOpenProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__addEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__buildLBoxBonusesInfo (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__buildSacksInfo (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__getSackLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__getSackToOpen (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__onTokensChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__parseAllSection (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__parseBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__parseGroupsSection (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__parseOneOfSection (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__removeEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__requestLootBoxOpen (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__tokenFilterFn (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__update (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper._HOSacksHelper__wrapToNyRandomResource (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getAllBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getBoxBonusesInfo (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getBoxPrices (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getMissionsCompleted (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getMissionsCountDown (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getMissionsDescription (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.getMissionsTotal (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.HOSacksHelper.onOpenBox (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.HOSacksHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.start (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IEventsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.ISystemMessages — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ISystemMessages — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ISystemMessages — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ISystemMessages — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ISystemMessages — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ItemsBonus.format (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ItemsBonus.getItems (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ItemsBonus.getList (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ItemsBonus.hasIconFormat (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.ItemsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest._bonusDecorator (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest._checkConditions (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest._checkVehicleConditions (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getBonusCount (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getChildren (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getCompensation (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getConditionsDescription (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getGroupType (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getParents (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getParentsName (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getProgressData (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getProgressExpiryTime (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getRawBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getSuitableVehicles (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.getUserType (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.hasBonusType (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.isAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.isCompensationPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.isCompleted (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.isCompletedByGroup (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.postBattleInfo (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.setChildren (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.setParents (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.setParentsName (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.shouldBeShown (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_METHOD → holiday_ops.helpers.ho_sacks_helper.Quest.showMissionAction (Runtime class dictionary)
- holiday_ops.helpers.ho_sacks_helper.Quest — DECLARES_PROPERTY → holiday_ops.helpers.ho_sacks_helper.Quest.linkedActions (Runtime property descriptor)
- holiday_ops.helpers.ho_sacks_helper.Quest — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.SackLootBox — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper.SackOwnerConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_sacks_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.helpers.ho_sacks_helper — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.helpers.ho_sacks_helper — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.helpers.ho_sacks_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_sacks_helper — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- holiday_ops.helpers.ho_sacks_helper — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.helpers.ho_sacks_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:24Z | runtime_introspection | Read-only REPL inventory: 217 symbols and 209 relationships.
