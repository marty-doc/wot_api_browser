# holiday_ops.gui.impl.tabs_controller runtime API

- Module: holiday_ops.gui.impl.tabs_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:57Z
- Symbols: 224
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.tabs_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ChallengeTabsController", 
    "DAYS_BETWEEN_FRIEND_TAB_REMINDER", 
    "FriendGladeTabsController", 
    "GladeTabsController", 
    "HOATMReward", 
    "HOMainTabsController", 
    "HOTabBarChallengeView", 
    "HOTabsController", 
    "HOWidgetTopMenu", 
    "HoMainMenuTabModel", 
    "HoTabModel", 
    "HolidayOps", 
    "IFriendServiceController", 
    "IGiftMachineController", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "IItemsCache", 
    "IWalletController", 
    "MarketplaceTabsController", 
    "NyTabBarFriendGladeView", 
    "NyTabBarMainView", 
    "NyTabBarMarketplaceView", 
    "TabsController", 
    "absolute_import", 
    "checkIsAllAvailableDiscountApplied", 
    "decorators", 
    "dependency", 
    "getHolidayOpsSetting", 
    "getPiggyBankStatus", 
    "getTotalSacksCount", 
    "hasCelebrityBubble", 
    "isCollectingAvailable", 
    "isSackOwnerPageVisited", 
    "isUnseenCelebrityQuestsAvailable", 
    "setHolidayOpsSetting", 
    "tabUpdateFunc", 
    "time_utils"
  ]
}

### holiday_ops.gui.impl.tabs_controller.ChallengeTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChallengeTabsController__hoController", 
    "_ChallengeTabsController__triggerHintsController", 
    "_updateCelebrityA", 
    "_updateSackOwner", 
    "_updateStaff", 
    "_updateTournament", 
    "getSettingKeysForUpdate", 
    "tabOrderKey"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.ChallengeTabsController._updateCelebrityA

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.ChallengeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.ChallengeTabsController._updateSackOwner

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.ChallengeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.ChallengeTabsController._updateStaff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.ChallengeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.ChallengeTabsController._updateTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.ChallengeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.ChallengeTabsController.getSettingKeysForUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.ChallengeTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.ChallengeTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.ChallengeTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.DAYS_BETWEEN_FRIEND_TAB_REMINDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FriendGladeTabsController__friendsService", 
    "_FriendGladeTabsController__hoController", 
    "_updateFair", 
    "_updateFir", 
    "_updateInstallation", 
    "_updateResources", 
    "_updateTown", 
    "clearData", 
    "tabOrderKey"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateFair

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateFir

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateInstallation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateTown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController.clearData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.GladeTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_GladeTabsController__hoController", 
    "_GladeTabsController__triggerHintsController", 
    "_updateFair", 
    "_updateFir", 
    "_updateInstallation", 
    "_updateResources", 
    "_updateTown", 
    "tabOrderKey"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateFair

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.GladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateFir

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.GladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateInstallation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.GladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.GladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateTown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.GladeTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.GladeTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.GladeTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOATMReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MARKETPLACE", 
    "MARKETPLACE_TOKEN", 
    "SACK_OWNER", 
    "SACK_OWNER_TOKEN", 
    "ShortName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_HOMainTabsController__friendsService", 
    "_HOMainTabsController__giftMachineCtrl", 
    "_HOMainTabsController__hoController", 
    "_HOMainTabsController__itemsCache", 
    "_HOMainTabsController__triggerHintsController", 
    "_getModelCls", 
    "_getTabs", 
    "_updateChallenge", 
    "_updateFriendChallenge", 
    "_updateFriendGlade", 
    "_updateFriends", 
    "_updateGiftMachine", 
    "_updateGlade", 
    "_updateMarketplace", 
    "_updateRewards", 
    "getIsFriendHangar", 
    "selectTab", 
    "tabOrderKey", 
    "updateIsFriendHangar"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._getModelCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateFriendChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateFriendGlade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateFriends

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateGiftMachine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateGlade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateMarketplace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController.getIsFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController.selectTab

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOMainTabsController.updateIsFriendHangar

- Kind: method
- Signature: (self, isFriendHangar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOMainTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFriendHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabBarChallengeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "GUEST_A", 
    "HEADQUARTERS", 
    "SACK_OWNER", 
    "TOURNAMENT", 
    "TOURNAMENT_COMPLETED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_createViewModel", 
    "_getModelCls", 
    "_getTabs", 
    "_iconNamePostfix", 
    "_selectedTabIdx", 
    "_tabActive", 
    "clearData", 
    "getCurrentTabName", 
    "getCustomTabsKeyUpdate", 
    "getDefaultTab", 
    "getSelectedName", 
    "getSelectedTabIdx", 
    "getSettingKeysForUpdate", 
    "isTabActive", 
    "selectTab", 
    "setSelectedTabIdx", 
    "tabs", 
    "updateTabModels", 
    "updateTabsModel"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController._getModelCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController._tabActive

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.clearData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.getCurrentTabName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.getCustomTabsKeyUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.getSelectedName

- Kind: method
- Signature: (self, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.getSelectedTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.getSettingKeysForUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.isTabActive

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.selectTab

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.setSelectedTabIdx

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController"
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.updateTabModels

- Kind: method
- Signature: (self, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOTabsController.updateTabsModel

- Kind: method
- Signature: (self, tabsName, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HOTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabsName", 
      "tabsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HOWidgetTopMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIsEnabled", 
    "setIsEnabled"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_tab_model.HoTabModel"
  ]
}

### holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_main_menu_tab_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_main_menu_tab_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_main_menu_tab_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getInfoCount", 
    "getIsCompleted", 
    "getName", 
    "getUnseenCount", 
    "setIconName", 
    "setInfoCount", 
    "setIsCompleted", 
    "setName", 
    "setUnseenCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.getInfoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.getUnseenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.setInfoCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HoTabModel.setUnseenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.HoTabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_tab_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController"
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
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

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController"
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController"
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController"
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController"
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController"
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController"
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IFriendServiceController", 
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

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onBuyStateChanged", 
    "onGoToBuyTokens", 
    "onLootListInfoUpdated", 
    "onLootListInfoWindowStateChanged", 
    "onRedButtonPress", 
    "onRedButtonStateChanged", 
    "onSkipAnimStateChanged", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.canApplyCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController"
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.canRedButtonPress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController"
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.canSkipAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController"
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.getLootListInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.goToBuyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.isBuyCoinVisited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController"
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.isBuyingCoinsAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController"
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.isEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController"
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.isGiftMachineBusy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController"
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.machineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController"
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.setInRequestState

- Kind: method
- Signature: (self, isInRequest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInRequest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.setMachineState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IGiftMachineController.updateGiftMachineBusyStatus

- Kind: method
- Signature: (self, isBusy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBusy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController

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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController"
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController"
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController"
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController"
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController"
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController"
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController", 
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

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsController"
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutResourceCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Kind: method
- Signature: (self, model, menuName, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "menuName", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.triggerHintsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController"
}

### holiday_ops.gui.impl.tabs_controller.IItemsCache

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

### holiday_ops.gui.impl.tabs_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IItemsCache"
}

### holiday_ops.gui.impl.tabs_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IItemsCache", 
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

### holiday_ops.gui.impl.tabs_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IItemsCache", 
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

### holiday_ops.gui.impl.tabs_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IItemsCache"
}

### holiday_ops.gui.impl.tabs_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IItemsCache", 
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

### holiday_ops.gui.impl.tabs_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IItemsCache", 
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

### holiday_ops.gui.impl.tabs_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IItemsCache"
}

### holiday_ops.gui.impl.tabs_controller.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IWalletController"
}

### holiday_ops.gui.impl.tabs_controller.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IWalletController"
}

### holiday_ops.gui.impl.tabs_controller.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IWalletController"
}

### holiday_ops.gui.impl.tabs_controller.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IWalletController"
}

### holiday_ops.gui.impl.tabs_controller.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.IWalletController"
}

### holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_updateCategory1", 
    "_updateCategory2", 
    "_updateCategory3", 
    "_updateCategory4", 
    "_updateCategory5", 
    "_updatePreviousCategory", 
    "tabOrderKey"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

### holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory1

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory5

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updatePreviousCategory

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.NyTabBarFriendGladeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "RESOURCES", 
    "TOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.tabs_controller.NyTabBarMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "RESOURCES", 
    "TOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.tabs_controller.NyTabBarMarketplaceView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "MAXIMUM_UNIQUE_TABS", 
    "NY18_CATEGORY", 
    "NY19_CATEGORY", 
    "NY20_CATEGORY", 
    "NY21_CATEGORY", 
    "NY22_CATEGORY", 
    "NY23_CATEGORY", 
    "NY24_CATEGORY", 
    "NY25_CATEGORY", 
    "NY26_CATEGORY", 
    "PREVIOUS_CATEGORIES", 
    "PREVIOUS_CATEGORY", 
    "REVERSED_ALL", 
    "VISIBLE_CATEGORIES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.tabs_controller.TabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_autoCreating", 
    "_createViewModel", 
    "_getTabs", 
    "_tabs", 
    "createTabModels", 
    "getDefaultTab", 
    "isVisited", 
    "setVisited", 
    "tabOrderKey", 
    "tabs", 
    "updateTabModel", 
    "updateTabModels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.tabs_controller.TabsController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.TabsController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.tabs_controller.TabsController.createTabModels

- Kind: method
- Signature: (self, tabsArray, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabsArray"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.tabs_controller.TabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.TabsController.isVisited

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.TabsController.setVisited

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.TabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.TabsController.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController"
}

### holiday_ops.gui.impl.tabs_controller.TabsController.updateTabModel

- Kind: method
- Signature: (self, tabName, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabName", 
      "tabsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.TabsController.updateTabModels

- Kind: method
- Signature: (self, tabsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.tabs_controller.TabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.checkIsAllAvailableDiscountApplied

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

### holiday_ops.gui.impl.tabs_controller.getHolidayOpsSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.getPiggyBankStatus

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

### holiday_ops.gui.impl.tabs_controller.getTotalSacksCount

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

### holiday_ops.gui.impl.tabs_controller.hasCelebrityBubble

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

### holiday_ops.gui.impl.tabs_controller.isCollectingAvailable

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

### holiday_ops.gui.impl.tabs_controller.isSackOwnerPageVisited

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
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.isUnseenCelebrityQuestsAvailable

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

### holiday_ops.gui.impl.tabs_controller.setHolidayOpsSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.tabs_controller.tabUpdateFunc

- Kind: function
- Signature: (tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 10, 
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

- holiday_ops.gui.impl.tabs_controller.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.ChallengeTabsController._updateCelebrityA (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.ChallengeTabsController._updateSackOwner (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.ChallengeTabsController._updateStaff (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.ChallengeTabsController._updateTournament (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.ChallengeTabsController.getSettingKeysForUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.ChallengeTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.ChallengeTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateFair (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateFir (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateInstallation (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateResources (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController._updateTown (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController.clearData (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.FriendGladeTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateFair (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateFir (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateInstallation (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateResources (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.GladeTabsController._updateTown (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.GladeTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.GladeTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.HOATMReward — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._getModelCls (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._getTabs (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateFriendChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateFriendGlade (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateFriends (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateGiftMachine (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateGlade (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateMarketplace (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController._updateRewards (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController.getIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController.selectTab (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOMainTabsController.updateIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOMainTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.HOTabBarChallengeView — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController._createViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController._getModelCls (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController._getTabs (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController._tabActive (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.clearData (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.getCurrentTabName (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.getCustomTabsKeyUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.getDefaultTab (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.getSelectedName (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.getSelectedTabIdx (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.getSettingKeysForUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.isTabActive (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.selectTab (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.setSelectedTabIdx (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.updateTabModels (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HOTabsController.updateTabsModel (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.HOTabsController.tabs (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.HOTabsController — INHERITS → gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.HOWidgetTopMenu — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel.getIsEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel.setIsEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoMainMenuTabModel — INHERITS → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_tab_model.HoTabModel (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.getIconName (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.getInfoCount (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.getIsCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.getName (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.getUnseenCount (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.setIconName (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.setInfoCount (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.setIsCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.setName (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.HoTabModel.setUnseenCount (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.HoTabModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IGiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IGiftMachineController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IHolidayOpsTriggerHintsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IWalletController.componentsStatuses (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IWalletController.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IWalletController.isNotAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IWalletController.isSyncing (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.IWalletController.status (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory1 (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory2 (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory3 (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory4 (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updateCategory5 (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController._updatePreviousCategory (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.MarketplaceTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.NyTabBarFriendGladeView — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.NyTabBarMainView — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.NyTabBarMarketplaceView — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.TabsController._createViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.TabsController._getTabs (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.TabsController.createTabModels (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.TabsController.getDefaultTab (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.TabsController.isVisited (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.TabsController.setVisited (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.TabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.TabsController.updateTabModel (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_METHOD → holiday_ops.gui.impl.tabs_controller.TabsController.updateTabModels (Runtime class dictionary)
- holiday_ops.gui.impl.tabs_controller.TabsController — DECLARES_PROPERTY → holiday_ops.gui.impl.tabs_controller.TabsController.tabs (Runtime property descriptor)
- holiday_ops.gui.impl.tabs_controller.TabsController — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.tabs_controller — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- holiday_ops.gui.impl.tabs_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.tabs_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:57Z | runtime_introspection | Read-only REPL inventory: 224 symbols and 215 relationships.
