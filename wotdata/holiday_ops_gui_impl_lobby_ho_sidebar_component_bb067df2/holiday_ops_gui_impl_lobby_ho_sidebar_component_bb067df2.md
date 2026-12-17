# holiday_ops.gui.impl.lobby.ho_sidebar_component runtime API

- Module: holiday_ops.gui.impl.lobby.ho_sidebar_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:06Z
- Symbols: 283
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.ho_sidebar_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "BaseStateObserver", 
    "CHALLENGE_TAB_TO_CAMERA_OBJ", 
    "ChallengeTabsController", 
    "Collections", 
    "CustomizationObjects", 
    "Event", 
    "FriendGladeTabsController", 
    "GUI_ITEM_TYPE", 
    "GladeTabsController", 
    "HOObjects", 
    "HOSidebar", 
    "HOWidgetTopMenu", 
    "HoSidebarModel", 
    "HolidayOps", 
    "HolidayOpsSoundConfigKeys", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundStates", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsState", 
    "ICelebrityController", 
    "ICelebritySceneController", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "ISettingsCore", 
    "IWalletController", 
    "MarketplaceTabsController", 
    "SimpleNotifier", 
    "SyncDataKeys", 
    "ViewComponent", 
    "ViewWithSidebarStateObserver", 
    "_GLADE_SOUNDS_MAP", 
    "_GUESTS_SOUNDS_MAP", 
    "_MARKETPLACE_SOUNDS_MAP", 
    "_SidebarStatesObserver", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "getCollectingCooldownTime", 
    "getLastPathSegment", 
    "getLobbyStateMachine", 
    "getMainMenuName", 
    "typing", 
    "uniprof", 
    "viewitems", 
    "visitor"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateCelebrityA

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateSackOwner

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateStaff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController.getSettingKeysForUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.Collections

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "NewYear18", 
    "NewYear19", 
    "NewYear20", 
    "NewYear21", 
    "NewYear22", 
    "NewYear23", 
    "NewYear24", 
    "NewYear25", 
    "NewYear26", 
    "Previous"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.CustomizationObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "WITH_RANDOM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateFair

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateFir

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateInstallation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateTown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController.clearData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateFair

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateFir

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateInstallation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateTown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_HOSidebar__celebrityController", 
    "_HOSidebar__celebritySceneController", 
    "_HOSidebar__checkCooldown", 
    "_HOSidebar__clearTabs", 
    "_HOSidebar__fillTabs", 
    "_HOSidebar__friendsService", 
    "_HOSidebar__getEntranceSoundEvent", 
    "_HOSidebar__getExitSoundEvent", 
    "_HOSidebar__getSoundEvent", 
    "_HOSidebar__getSoundStateGroup", 
    "_HOSidebar__getSoundStateValue", 
    "_HOSidebar__hoController", 
    "_HOSidebar__onCelebCompletedTokensUpdated", 
    "_HOSidebar__onChangeTab", 
    "_HOSidebar__onDataUpdated", 
    "_HOSidebar__onExitTab", 
    "_HOSidebar__onFriendsUpdated", 
    "_HOSidebar__onInventoryUpdate", 
    "_HOSidebar__onQuestUpdated", 
    "_HOSidebar__onResourcesUpdated", 
    "_HOSidebar__onSacksUpdated", 
    "_HOSidebar__onSettingsChanged", 
    "_HOSidebar__onSwitchView", 
    "_HOSidebar__onTriggerHintsStateChanged", 
    "_HOSidebar__onWalletStatusChanged", 
    "_HOSidebar__selectTab", 
    "_HOSidebar__settingsCore", 
    "_HOSidebar__triggerHintsController", 
    "_HOSidebar__updateTabs", 
    "_HOSidebar__validateTabs", 
    "_HOSidebar__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__checkCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__clearTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__fillTabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getEntranceSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getExitSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundEvent

- Kind: method
- Signature: (self, eventType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundStateGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundStateValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onCelebCompletedTokensUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onChangeTab

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onDataUpdated

- Kind: method
- Signature: (self, keys, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keys", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onExitTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onFriendsUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onQuestUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onResourcesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSacksUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSwitchView

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onTriggerHintsStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onWalletStatusChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__selectTab

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__updateTabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabName", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__validateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HOWidgetTopMenu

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "VIEW_NAME_CHALLENGE", 
    "VIEW_NAME_FRIEND_GLADE", 
    "VIEW_NAME_GLADE", 
    "VIEW_NAME_MARKETPLACE", 
    "_initialize", 
    "getTriggerHintTabsType", 
    "triggerHintTabs"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.ho_sidebar_common_model.HoSidebarCommonModel"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_sidebar_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel.getTriggerHintTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_sidebar_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel.triggerHintTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOps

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundConfigKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ENTRANCE_EVENT", 
    "EXIT_EVENT", 
    "STATE_GROUP", 
    "STATE_VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ADD_COLOR_FIR", 
    "ADD_TOY_BIG_GARLANDS", 
    "ADD_TOY_KITCHEN_ATTRACTION", 
    "ADD_TOY_KITCHEN_BBQ", 
    "ADD_TOY_KITCHEN_TABLE", 
    "ADD_TOY_SNOWTANK", 
    "ADD_TOY_SNOWTANK_LIGHT", 
    "ADD_TOY_TREE", 
    "ADD_TOY_TREE_DOWN", 
    "ALBUM_SELECT_2018", 
    "ALBUM_SELECT_2018_EXIT", 
    "ALBUM_SELECT_2019", 
    "ALBUM_SELECT_2019_EXIT", 
    "ALBUM_SELECT_2020", 
    "ALBUM_SELECT_2020_EXIT", 
    "ALBUM_SELECT_2021", 
    "ALBUM_SELECT_2021_EXIT", 
    "ALBUM_SELECT_2022", 
    "ALBUM_SELECT_2022_EXIT", 
    "ALBUM_SELECT_2023", 
    "ALBUM_SELECT_2023_EXIT", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_A_EXIT", 
    "CELEBRITY_CAT", 
    "CELEBRITY_CAT_EXIT", 
    "CELEBRITY_EXIT", 
    "CELEBRITY_HQ", 
    "CELEBRITY_HQ_EXIT", 
    "CELEBRITY_SCREEN_REWARD", 
    "CELEBRITY_SCREEN_REWARD_EXIT", 
    "CHALLENGE", 
    "CHALLENGE_EXIT", 
    "CHANGE_CITY_NAME", 
    "CITY_NAME_SELECTING_ENTER", 
    "ENTER_CUSTOM", 
    "FAIR", 
    "FAIR_EXIT", 
    "FRIENDS", 
    "FRIENDS_EXIT", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "GIFT_MACHINE_DEFAULT_TRANSITION", 
    "GIFT_MACHINE_SWITCH", 
    "GLADE", 
    "GLADE_EXIT", 
    "MARKETPLACE", 
    "MARKETPLACE_EXIT", 
    "REMOVE_COLOR_FIR", 
    "REMOVE_SACK_OWNER_EFFECT", 
    "REMOVE_TOY_EFFECT_CIRCLE", 
    "REMOVE_TOY_EFFECT_EXPL", 
    "REMOVE_TOY_EFFECT_SMALL", 
    "RESOURCES", 
    "RESOURCES_EXIT", 
    "REWARDS_LEVELS", 
    "REWARDS_LEVELS_EXIT", 
    "SACK_OWNER", 
    "SACK_OWNER_EXIT", 
    "SIDE_BAR_CLICK", 
    "SNOWTANK", 
    "SNOWTANK_EXIT", 
    "TAB_BAR_CLICK", 
    "TOYS", 
    "TOYS_EXIT", 
    "TRANSITION_CELEBRITY", 
    "TRANSITION_FAIR", 
    "TRANSITION_INSTALLATION", 
    "TRANSITION_RESOURCES", 
    "TRANSITION_TREE", 
    "TREE", 
    "TREE_EXIT", 
    "TUTORIAL_START", 
    "UNDER_SPACE", 
    "UNDER_SPACE_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_HQ", 
    "CHALLENGE", 
    "FAIR", 
    "FRIENDS", 
    "FRIEND_HANGAR", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "HANGAR", 
    "HANGAR_VENDOR", 
    "HANGAR_VENDOR_ANIM", 
    "HANGAR_VENDOR_ANIM_OFF", 
    "HANGAR_VENDOR_ANIM_ON", 
    "HANGAR_VENDOR_MAIN", 
    "HANGAR_VENDOR_SHOP", 
    "MARKETPLACE", 
    "RESOURCES", 
    "REWARDS_LEVELS", 
    "SACK_OWNER", 
    "SNOWTANK", 
    "STATE_CELEBRITY", 
    "STATE_OVERLAY_HANGAR_GENERAL", 
    "STATE_OVERLAY_HANGAR_GENERAL_OFF", 
    "STATE_OVERLAY_HANGAR_GENERAL_ON", 
    "TOYS", 
    "TREE", 
    "UNDER_SPACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Kind: method
- Signature: (self, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keyName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Kind: method
- Signature: (self, eventKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.onEnterView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.onExitView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.playEvent

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setEnterViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setFriendHangarState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setGiftMachineAnimState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setGiftMachineState

- Kind: method
- Signature: (cls, isShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isShop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setHangarFilteredState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setHangarPlaceFriends

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setOverlayState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setRTPC

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setState

- Kind: method
- Signature: (cls, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setSwitch

- Kind: method
- Signature: (cls, group, switch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "group", 
      "switch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._switchCameraToTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.doActionByCelebActionToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getAllReceivedTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "guestNames", 
      "actionTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getAllTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "guestNames", 
      "actionTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getCompletedGuestQuestsCount

- Kind: method
- Signature: (self, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.isGuestQuestCompleted

- Kind: method
- Signature: (self, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.isGuestQuestsCompletedFully

- Kind: method
- Signature: (self, guestNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Kind: method
- Signature: (self, model, menuName, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.triggerHintsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory1

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory5

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updatePreviousCategory

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier", 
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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.SyncDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.onEnterState

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.onExitState

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_sidebar_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.g_clientUpdateManager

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.getCollectingCooldownTime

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

### holiday_ops.gui.impl.lobby.ho_sidebar_component.getLastPathSegment

- Kind: function
- Signature: (stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.getMainMenuName

- Kind: function
- Signature: (stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_sidebar_component.viewitems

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

- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver.onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateCelebrityA (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateSackOwner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateStaff (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController._updateTournament (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController.getSettingKeysForUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ChallengeTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.Collections — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.CustomizationObjects — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateFair (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateFir (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateInstallation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController._updateTown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController.clearData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.FriendGladeTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateFair (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateFir (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateInstallation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController._updateTown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.GladeTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__checkCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__clearTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__fillTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getEntranceSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getExitSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__getSoundStateValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onCelebCompletedTokensUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onChangeTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onExitTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onFriendsUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onInventoryUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onQuestUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onResourcesUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSacksUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onSwitchView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onTriggerHintsStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__onWalletStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__selectTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__updateTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._HOSidebar__validateTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOSidebar — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HOWidgetTopMenu — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel.getTriggerHintTabsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel.triggerHintTabs (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HoSidebarModel — INHERITS → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.ho_sidebar_common_model.HoSidebarCommonModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundConfigKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsSoundsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOpsState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebrityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IHolidayOpsTriggerHintsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.componentsStatuses (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isNotAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.isSyncing (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController.status (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory1 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory2 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory3 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory4 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updateCategory5 (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController._updatePreviousCategory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.MarketplaceTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component.ViewWithSidebarStateObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_sidebar_component._SidebarStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_sidebar_component — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.ho_sidebar_component — IMPORTS → Event (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_sidebar_component — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_sidebar_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_sidebar_component — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_sidebar_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:06Z | runtime_introspection | Read-only REPL inventory: 283 symbols and 283 relationships.
