# one_time_gift.gui.game_control.one_time_gift_controller runtime API

- Module: one_time_gift.gui.game_control.one_time_gift_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:58Z
- Symbols: 341
- Resources: 0

## Runtime symbols

### one_time_gift.gui.game_control.one_time_gift_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "BattleReplay", 
    "BranchListType", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "FUNCTIONAL_FLAG", 
    "GUI_NATIONS", 
    "ICustomizationService", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "IOneTimeGiftController", 
    "ISeniorityAwardsController", 
    "ISettingsCore", 
    "MAX_OTG_VEH_LEVEL", 
    "Notifiable", 
    "OTGEvent", 
    "OTG_ERROR_CODES", 
    "OTG_GAME_PARAMS_KEY", 
    "OTG_LOCK_SOURCE_NAME", 
    "OneTimeGiftConfig", 
    "OneTimeGiftController", 
    "OneTimeGiftStateMachine", 
    "OrderedDict", 
    "REQ_CRITERIA", 
    "SENIORITY_AWARDS_RECEIVED_TOKEN", 
    "SYS_MESSAGE_TYPE", 
    "SimpleNotifier", 
    "StringEvent", 
    "TRAINING_FLAGS", 
    "TechTreeBranch", 
    "UI_STORAGE_KEYS", 
    "WDRRewardHelper", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "g_messengerEvents", 
    "g_techTreeDP", 
    "getOneTimeGiftBranchesCfg", 
    "getWDRSeniorityAwardsEventBanner", 
    "lockNotificationManager", 
    "logging", 
    "nations", 
    "nextTick", 
    "one_time_gift_token", 
    "serverSettingsChangeListener", 
    "time_utils", 
    "typing"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.BranchListType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.Event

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

### one_time_gift.gui.game_control.one_time_gift_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Event", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.EventManager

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

### one_time_gift.gui.game_control.one_time_gift_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventManager", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventManager"
}

### one_time_gift.gui.game_control.one_time_gift_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventManager", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache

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

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext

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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branchId", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchListType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore"
}

### one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.MAX_OTG_VEH_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OTGEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CONFIRM", 
    "ENTRY_POINT_CLICK", 
    "ERROR", 
    "INFO_CLICK", 
    "INTRO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.OTG_ERROR_CODES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLED", 
    "NOT_ACTIVE", 
    "NOT_AVAILABLE", 
    "NOT_OWNED", 
    "RENTED", 
    "REWARD_RECEIVED", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.OTG_GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.game_control.one_time_gift_controller.OTG_LOCK_SOURCE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "one_time_gift.helpers.server_settings.OneTimeGiftConfig"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/helpers/server_settings.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/helpers/server_settings.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/helpers/server_settings.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "_OneTimeGiftController__areBaseRewardsReceived", 
    "_OneTimeGiftController__areWDRRewardsReceived", 
    "_OneTimeGiftController__c11nService", 
    "_OneTimeGiftController__getAccountCreationTime", 
    "_OneTimeGiftController__getBranchSets", 
    "_OneTimeGiftController__getBranches", 
    "_OneTimeGiftController__getEntryPointTimerDelta", 
    "_OneTimeGiftController__getRewardNotificationDelta", 
    "_OneTimeGiftController__groupAndSortBranches", 
    "_OneTimeGiftController__hasOTGToken", 
    "_OneTimeGiftController__isCustomizationState", 
    "_OneTimeGiftController__itemsCache", 
    "_OneTimeGiftController__lobbyContext", 
    "_OneTimeGiftController__onC11nVisibilityChanged", 
    "_OneTimeGiftController__onChatMessageReceived", 
    "_OneTimeGiftController__onServerSettingsChanged", 
    "_OneTimeGiftController__onTokensUpdated", 
    "_OneTimeGiftController__readBranchesFromConfig", 
    "_OneTimeGiftController__resetTimer", 
    "_OneTimeGiftController__seniorityAwardsCtrl", 
    "_OneTimeGiftController__settingsCore", 
    "_OneTimeGiftController__startStateMachine", 
    "_OneTimeGiftController__timerUpdate", 
    "_OneTimeGiftController__updateOTGSettings", 
    "_OneTimeGiftController__validateBranchToReceive", 
    "_getCallbacks", 
    "_getEvents", 
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "fini", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "init", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onEntryPointClicked", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "onShowInfoClicked", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "onViewError"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "one_time_gift.skeletons.gui.game_control.IOneTimeGiftController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__areBaseRewardsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__areWDRRewardsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getAccountCreationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getBranchSets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getBranches

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getEntryPointTimerDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getRewardNotificationDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__groupAndSortBranches

- Kind: method
- Signature: (branches)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "branches"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__hasOTGToken

- Kind: method
- Signature: (mapping)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mapping"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__isCustomizationState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onC11nVisibilityChanged

- Kind: method
- Signature: (self, isInCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInCustomization"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onChatMessageReceived

- Kind: method
- Signature: (self, *ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__readBranchesFromConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__startStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__updateOTGSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__validateBranchToReceive

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branchId", 
      "fromList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchListType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController"
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/one_time_gift_controller.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/machine.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.SENIORITY_AWARDS_RECEIVED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.StringEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.StringEvent"
}

### one_time_gift.gui.game_control.one_time_gift_controller.TRAINING_FLAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TechTreeBranch(branchId, vehCDs)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "branchId", 
    "vehCDs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TechTreeBranch object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TechTreeBranch object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch.branchId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch"
}

### one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch.vehCDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch"
}

### one_time_gift.gui.game_control.one_time_gift_controller.UI_STORAGE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WDRRewardHelper__exitWDRFlow", 
    "_WDRRewardHelper__onWDRBranchReceived", 
    "_WDRRewardHelper__onWDRBranchRequestError", 
    "_WDRRewardHelper__onWDRBranchSelectionClosed", 
    "_WDRRewardHelper__onWDRCompensationRequestError", 
    "_WDRRewardHelper__onWDRCompensationScreenClosed", 
    "_WDRRewardHelper__otgCtrl", 
    "_WDRRewardHelper__processWDRBranchSelection", 
    "_WDRRewardHelper__processWDRCompensation", 
    "_WDRRewardHelper__requestWDRCompensation", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__exitWDRFlow

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchReceived

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchRequestError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchSelectionClosed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRCompensationRequestError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRCompensationScreenClosed

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__processWDRBranchSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__processWDRCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__requestWDRCompensation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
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

### one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper.process

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller._logger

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

### one_time_gift.gui.game_control.one_time_gift_controller.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.getOneTimeGiftBranchesCfg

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
    "filename": "one_time_gift/scripts/common/one_time_gift_common/one_time_gift_branches_config.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.getWDRSeniorityAwardsEventBanner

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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.lockNotificationManager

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

### one_time_gift.gui.game_control.one_time_gift_controller.nextTick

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.game_control.one_time_gift_controller.serverSettingsChangeListener

- Kind: function
- Signature: (*configKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- one_time_gift.gui.game_control.one_time_gift_controller.BranchListType — INHERITS → enum.Enum (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.EventManager — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.EventManager.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventManager — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.EventManager.register (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventManager — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.EventManager.hasAnyListener (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getEvents (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getListeners (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._subscribe (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.Event — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.Event.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.buyItems (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.closeCustomization (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.createCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.destroyCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getAnchorParams (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCamouflages (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getHightlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemByCD (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemByID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getItems (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getPaints (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getSelectionMode (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getStyles (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.highlightRegions (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.init (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isRegionSelected (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.resetHighlighting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.selectRegions (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.sellItem (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setDOFenabled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setDOFparams (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.showCustomization (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.startHighlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.stopHighlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.isOver3dScene (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.init (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.update (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.items (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache.waitForSync (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.update (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.config (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applySetting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applySettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.getSetting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.init (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.packSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.isReady (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.options (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore.storages (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.addNotificator (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.addNotificators (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.clearNotification (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.startNotification (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.Notifiable.stopNotification (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OTGEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OTG_ERROR_CODES — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig.asDict (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig.defaults (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig.replace (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftConfig — INHERITS → one_time_gift.helpers.server_settings.OneTimeGiftConfig (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__areBaseRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__areWDRRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getAccountCreationTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getBranchSets (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getBranches (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getEntryPointTimerDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__getRewardNotificationDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__groupAndSortBranches (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__hasOTGToken (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__isCustomizationState (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onC11nVisibilityChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onChatMessageReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onServerSettingsChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__onTokensUpdated (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__readBranchesFromConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__resetTimer (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__startStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__timerUpdate (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__updateOTGSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._OneTimeGiftController__validateBranchToReceive (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._getCallbacks (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController._getEvents (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.init (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onAccountBecomeNonPlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onAccountBecomePlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onDisconnected (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onLobbyInited (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onPrbEntitySwitched (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onUnitPlayerRemoved (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onUnitPlayerStateChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftController — INHERITS → one_time_gift.skeletons.gui.game_control.IOneTimeGiftController (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine.configure (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OneTimeGiftStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.clear (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.copy (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.fromkeys (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.items (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.iteritems (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.iterkeys (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.itervalues (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.keys (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.move_to_end (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.pop (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.popitem (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.setdefault (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.update (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict.values (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.StringEvent — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.StringEvent.token (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._asdict (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._make (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch._replace (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch.branchId (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch — DECLARES_PROPERTY → one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch.vehCDs (Runtime property descriptor)
- one_time_gift.gui.game_control.one_time_gift_controller.TechTreeBranch — INHERITS → __builtin__.tuple (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.UI_STORAGE_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__exitWDRFlow (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchRequestError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRBranchSelectionClosed (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRCompensationRequestError (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__onWDRCompensationScreenClosed (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__processWDRBranchSelection (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__processWDRCompensation (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper._WDRRewardHelper__requestWDRCompensation (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — DECLARES_METHOD → one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper.process (Runtime class dictionary)
- one_time_gift.gui.game_control.one_time_gift_controller.WDRRewardHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.game_control.one_time_gift_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.game_control.one_time_gift_controller — IMPORTS → BattleReplay (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller — IMPORTS → logging (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller — IMPORTS → nations (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller — IMPORTS → one_time_gift_common.one_time_gift_token (Runtime module namespace reference)
- one_time_gift.gui.game_control.one_time_gift_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:58Z | runtime_introspection | Read-only REPL inventory: 341 symbols and 344 relationships.
