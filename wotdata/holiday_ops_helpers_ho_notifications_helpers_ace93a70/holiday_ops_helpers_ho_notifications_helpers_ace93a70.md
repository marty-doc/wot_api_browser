# holiday_ops.helpers.ho_notifications_helpers runtime API

- Module: holiday_ops.helpers.ho_notifications_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:20Z
- Symbols: 132
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.ho_notifications_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "HOFriendServiceDataTokens", 
    "HolidayOpsGFNotificationTemplates", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ISystemMessages", 
    "LootBoxNotificationHelper", 
    "NewYearLootBoxes", 
    "Notifiable", 
    "NotificationPriorityLevel", 
    "PeriodicNotifier", 
    "R", 
    "SM_TYPE", 
    "SystemMessages", 
    "TokensRequester", 
    "_TIME_DELAY_CONSTANT", 
    "absolute_import", 
    "backport", 
    "checkAndNotifyAllDecorationReceived", 
    "dependency", 
    "findFirst", 
    "itemgetter", 
    "pushGFNotification", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops.helpers.ho_notifications_helpers.HOFriendServiceDataTokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ALL", 
    "ALL_DECORATIONS", 
    "CELEBRITY_QUEST_COMPLETED", 
    "GUEST_ANIMS", 
    "GUEST_A_DECORATIONS", 
    "GUEST_A_QUEST_ANIM_1", 
    "GUEST_A_QUEST_ANIM_2", 
    "GUEST_A_QUEST_ANIM_3", 
    "GUEST_A_QUEST_COMPLETED", 
    "GUEST_A_QUEST_DECORATION_1", 
    "GUEST_A_QUEST_DECORATION_2", 
    "GUEST_A_QUEST_DECORATION_3", 
    "GUEST_A_QUEST_DECORATION_4", 
    "GUEST_A_QUEST_DECORATION_5", 
    "GUEST_A_QUEST_STORY_1", 
    "GUEST_QUESTS", 
    "HANGAR_DECORATIONS", 
    "HANGAR_DECORATION_FAIR", 
    "HANGAR_DECORATION_FIR", 
    "HANGAR_DECORATION_INSTALLATION", 
    "HO_PIGGY_BANK_RESOURCE_COLLECTING", 
    "SACK_OWNER_UNLOCK", 
    "UNLOCKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_notifications_helpers.HolidayOpsGFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "HO_ATTACHED_3D_REWARDS", 
    "HO_CHALLENGE_REWARDS", 
    "HO_MASTERY_REWARDS", 
    "HO_NEW_REWARD_KIT", 
    "HO_PIGGY_BANK_MULTIPLE_REWARDS", 
    "HO_PIGGY_BANK_ONE_REWARD", 
    "HO_QUEST_REWARDS", 
    "HO_RECEIVING_AWARDS", 
    "HO_RESOURCES_REMINDER", 
    "HO_SACKS_RARE_LOOT", 
    "HO_SACK_OWNER_MISSION_COMPLETED", 
    "HO_SACK_OWNER_REMINDER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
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

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController"
}

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache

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

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache", 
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

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache", 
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

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache", 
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

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache", 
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

### holiday_ops.helpers.ho_notifications_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.IItemsCache"
}

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages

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

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages", 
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

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages", 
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

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages"
}

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages", 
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

### holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.ISystemMessages", 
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

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LootBoxNotificationHelper__clear", 
    "_LootBoxNotificationHelper__hoController", 
    "_LootBoxNotificationHelper__itemsCache", 
    "_LootBoxNotificationHelper__notify", 
    "_LootBoxNotificationHelper__pushNewLootBoxesNotification", 
    "_LootBoxNotificationHelper__systemMessages", 
    "_LootBoxNotificationHelper__timeTillNextNotification", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "prepareNotifications"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_notifications_helpers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__notify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_notifications_helpers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__pushNewLootBoxesNotification

- Kind: method
- Signature: (self, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_notifications_helpers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__timeTillNextNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_notifications_helpers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_notifications_helpers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_notifications_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onLobbyInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_notifications_helpers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_notifications_helpers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.NewYearLootBoxes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.helpers.ho_notifications_helpers.Notifiable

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

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable", 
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

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable", 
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

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable", 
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

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable", 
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

### holiday_ops.helpers.ho_notifications_helpers.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.Notifiable", 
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

### holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel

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

### holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel", 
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

### holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier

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

### holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_TokensRequester__clearLootBoxes", 
    "_TokensRequester__createLootBoxes", 
    "_TokensRequester__requestTokensCache", 
    "_TokensRequester__updateLootBoxes", 
    "_preprocessValidData", 
    "_requestCache", 
    "clear", 
    "getAttemptsAfterGuaranteedRewards", 
    "getAttemptsAfterRewardsWithBonusProbability", 
    "getFreeLootBoxes", 
    "getLastViewedProgress", 
    "getLootBoxByID", 
    "getLootBoxByTokenID", 
    "getLootBoxRerollHistory", 
    "getLootBoxes", 
    "getLootBoxesCountByType", 
    "getLootBoxesStats", 
    "getRerollState", 
    "getToken", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenInfo", 
    "getTokens", 
    "getTokensByPrefixAndPostfix", 
    "hasTokenCountChanged", 
    "isTokenAvailable", 
    "itemsFactory", 
    "lobbyContext", 
    "markTokenProgressAsViewed", 
    "onDisconnected", 
    "updateAllLootBoxes"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ITokensRequester"
  ]
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__clearLootBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "isRemove"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__createLootBoxes

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__requestTokensCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__updateLootBoxes

- Kind: method
- Signature: (self, tokensCache, rerollHistory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokensCache", 
      "rerollHistory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester._requestCache

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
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

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getAttemptsAfterGuaranteedRewards

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getAttemptsAfterRewardsWithBonusProbability

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getFreeLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLastViewedProgress

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxByID

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxByTokenID

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxRerollHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxesCountByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getRerollState

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenCount

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenExpiryTime

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenInfo

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokensByPrefixAndPostfix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.hasTokenCountChanged

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.isTokenAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.markTokenProgressAsViewed

- Kind: method
- Signature: (self, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers.TokensRequester.updateAllLootBoxes

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_notifications_helpers.TokensRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/tokens_requester.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.helpers.ho_notifications_helpers._TIME_DELAY_CONSTANT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### holiday_ops.helpers.ho_notifications_helpers.checkAndNotifyAllDecorationReceived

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

### holiday_ops.helpers.ho_notifications_helpers.findFirst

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

### holiday_ops.helpers.ho_notifications_helpers.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_notifications_helpers.pushGFNotification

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

### holiday_ops.helpers.ho_notifications_helpers.viewitems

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

### holiday_ops.helpers.ho_notifications_helpers.viewvalues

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

- holiday_ops.helpers.ho_notifications_helpers.HOFriendServiceDataTokens — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.HolidayOpsGFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages — DECLARES_PROPERTY → holiday_ops.helpers.ho_notifications_helpers.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.helpers.ho_notifications_helpers.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__clear (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__notify (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__pushNewLootBoxesNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper._LootBoxNotificationHelper__timeTillNextNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.LootBoxNotificationHelper — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.NewYearLootBoxes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.Notifiable.addNotificator (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.Notifiable.addNotificators (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.Notifiable.clearNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.Notifiable.startNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.Notifiable.stopNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__clearLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__createLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__requestTokensCache (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester._TokensRequester__updateLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester._preprocessValidData (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester._requestCache (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getAttemptsAfterGuaranteedRewards (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getAttemptsAfterRewardsWithBonusProbability (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getFreeLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLastViewedProgress (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxByID (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxByTokenID (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxRerollHistory (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxesCountByType (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getLootBoxesStats (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getRerollState (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getToken (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenExpiryTime (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokenInfo (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokens (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.getTokensByPrefixAndPostfix (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.hasTokenCountChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.isTokenAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.markTokenProgressAsViewed (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — DECLARES_METHOD → holiday_ops.helpers.ho_notifications_helpers.TokensRequester.updateAllLootBoxes (Runtime class dictionary)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.TokensRequester — INHERITS → skeletons.gui.shared.utils.requesters.ITokensRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_notifications_helpers — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.helpers.ho_notifications_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.helpers.ho_notifications_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_notifications_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:20Z | runtime_introspection | Read-only REPL inventory: 132 symbols and 130 relationships.
