# gui.impl.lobby.page.lobby_footer runtime API

- Module: gui.impl.lobby.page.lobby_footer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:29Z
- Symbols: 175
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.lobby_footer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ChatsPresenter", 
    "ContactsListPresenter", 
    "DefaultModel", 
    "IGlobalListener", 
    "IPlatoonController", 
    "LobbyFooter", 
    "NotificationsCenterPresenter", 
    "PlatoonPresenter", 
    "R", 
    "ReferralProgramPresenter", 
    "ServerInfoPresenter", 
    "SessionStatsPresenter", 
    "VehicleComparePresenter", 
    "ViewComponent", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "showLobbyMenu", 
    "t"
  ]
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_ChatsPresenter__appLoader", 
    "_ChatsPresenter__getChannelsList", 
    "_ChatsPresenter__lobbyContext", 
    "_ChatsPresenter__onChatsAction", 
    "_ChatsPresenter__onDeleteMessageAction", 
    "_ChatsPresenter__onServerSettingChanged", 
    "_ChatsPresenter__onViewMessageAction", 
    "_ChatsPresenter__onWindowAnchorPositionUpdated", 
    "_ChatsPresenter__onWindowMinimize", 
    "_ChatsPresenter__onWindowPopulate", 
    "_ChatsPresenter__requestChange", 
    "_ChatsPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__getChannelsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/chats_presenter.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onChatsAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onDeleteMessageAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onViewMessageAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowAnchorPositionUpdated

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowMinimize

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/chats_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowPopulate

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/chats_presenter.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__requestChange

- Kind: method
- Signature: (self, clientID, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clientID", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/chats_presenter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/chats_presenter.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/chats_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/chats_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/chats_presenter.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/chats_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.ChatsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_footer.ChatsPresenter"
}

### gui.impl.lobby.page.lobby_footer.ContactsListPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ContactsListPresenter__onUserActionReceived", 
    "_ContactsListPresenter__onUserStatusUpdated", 
    "_ContactsListPresenter__onUsersListReceived", 
    "_ContactsListPresenter__updateContactsCount", 
    "_ContactsListPresenter__usersStorage", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUserActionReceived

- Kind: method
- Signature: (self, actionID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/contacts_list_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUserStatusUpdated

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/contacts_list_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/contacts_list_presenter.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__updateContactsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/contacts_list_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ContactsListPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/contacts_list_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ContactsListPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/contacts_list_presenter.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.DefaultModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getOldStyle", 
    "onOpenGameMenu", 
    "setOldStyle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.lobby_footer.DefaultModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.DefaultModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/default_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.DefaultModel.getOldStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.DefaultModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/default_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.DefaultModel.setOldStyle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.DefaultModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/default_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IGlobalListener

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

### gui.impl.lobby.page.lobby_footer.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IGlobalListener", 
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

### gui.impl.lobby.page.lobby_footer.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IGlobalListener", 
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

### gui.impl.lobby.page.lobby_footer.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IGlobalListener", 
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

### gui.impl.lobby.page.lobby_footer.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IGlobalListener", 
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

### gui.impl.lobby.page.lobby_footer.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.LobbyFooter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LobbyFooter__platoonCtrl", 
    "_LobbyFooter__showLobbyMenu", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getPopOverLayer", 
    "_initChildren", 
    "setOldStyleViewFlag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.page.lobby_footer.LobbyFooter._LobbyFooter__showLobbyMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.LobbyFooter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_footer.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.LobbyFooter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.LobbyFooter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_footer.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.LobbyFooter._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.LobbyFooter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_footer.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.LobbyFooter._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.LobbyFooter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_footer.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.LobbyFooter.setOldStyleViewFlag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.LobbyFooter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/lobby_footer.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.LobbyFooter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_footer.LobbyFooter"
}

### gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_NotificationsCenterPresenter__onNotificationReceived", 
    "_NotificationsCenterPresenter__onNotifiedMessagesCountChange", 
    "_NotificationsCenterPresenter__updateNotifiedMessagesCount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotificationReceived

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/notifications_center_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotifiedMessagesCountChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/notifications_center_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__updateNotifiedMessagesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/notifications_center_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/notifications_center_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/notifications_center_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter"
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PlatoonPresenter__appLoader", 
    "_PlatoonPresenter__getPlayerIndex", 
    "_PlatoonPresenter__getTooltip", 
    "_PlatoonPresenter__hangarGuiCtrl", 
    "_PlatoonPresenter__isNotAllowedQueueType", 
    "_PlatoonPresenter__onUpdatePrbControls", 
    "_PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onInPlatoonAction", 
    "_onLoading", 
    "_onUpdatePlatoon", 
    "createPopOver", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "onUnitSizeChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._PlatoonPresenter__getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._PlatoonPresenter__getTooltip

- Kind: method
- Signature: (self, extendedSquadInfoVo, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extendedSquadInfoVo", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._onInPlatoonAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter._onUpdatePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onArenaJoinFailure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onEnqueueError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onEnqueued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onKickedFromArena

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onKickedFromQueue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.PlatoonPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_footer.PlatoonPresenter"
}

### gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ReferralProgramPresenter__onClick", 
    "_ReferralProgramPresenter__onReferralStateChanged", 
    "_ReferralProgramPresenter__referralCtrl", 
    "_ReferralProgramPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/referral_program_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__onReferralStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/referral_program_presenter.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/referral_program_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/referral_program_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/referral_program_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter"
}

### gui.impl.lobby.page.lobby_footer.ServerInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ServerInfoPresenter__connectionMgr", 
    "_ServerInfoPresenter__onServersUpdate", 
    "_ServerInfoPresenter__settingsCore", 
    "_ServerInfoPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getColorBlindMode", 
    "_getEvents", 
    "_onLoading", 
    "_setColorblindSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._ServerInfoPresenter__onServersUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._ServerInfoPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._getColorBlindMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._setColorblindSettings

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/server_info_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.ServerInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_footer.ServerInfoPresenter"
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SessionStatsPresenter__itemsCache", 
    "_SessionStatsPresenter__lobbyContext", 
    "_SessionStatsPresenter__onCacheResync", 
    "_SessionStatsPresenter__onServerSettingChanged", 
    "_SessionStatsPresenter__updateBattleCount", 
    "_SessionStatsPresenter__updateSessionStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/session_stats_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/session_stats_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__updateBattleCount

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/session_stats_presenter.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__updateSessionStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/session_stats_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/session_stats_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/session_stats_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/session_stats_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/session_stats_presenter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.SessionStatsPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/session_stats_presenter.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.VehicleComparePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleComparePresenter__comparisonBasket", 
    "_VehicleComparePresenter__itemsCache", 
    "_VehicleComparePresenter__onCountChanged", 
    "_VehicleComparePresenter__updateIsEnabled", 
    "_VehicleComparePresenter__updateVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__onCountChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__updateVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/vehicle_compare_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.page.lobby_footer.VehicleComparePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_footer.VehicleComparePresenter"
}

### gui.impl.lobby.page.lobby_footer.ViewComponent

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

### gui.impl.lobby.page.lobby_footer.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent"
}

### gui.impl.lobby.page.lobby_footer.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent"
}

### gui.impl.lobby.page.lobby_footer.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.lobby_footer.ViewComponent", 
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

### gui.impl.lobby.page.lobby_footer.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.page.lobby_footer._logger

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

### gui.impl.lobby.page.lobby_footer.showLobbyMenu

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 530, 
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

- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__getChannelsList (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onChatsAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onDeleteMessageAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onServerSettingChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onViewMessageAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowAnchorPositionUpdated (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowMinimize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowPopulate (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__requestChange (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ChatsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_footer.ChatsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_footer.ChatsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUserActionReceived (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUserStatusUpdated (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUsersListReceived (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__updateContactsCount (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ContactsListPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ContactsListPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ContactsListPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.DefaultModel — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.DefaultModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.DefaultModel — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.DefaultModel.getOldStyle (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.DefaultModel — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.DefaultModel.setOldStyle (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.DefaultModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.LobbyFooter._LobbyFooter__showLobbyMenu (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.LobbyFooter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.LobbyFooter._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.LobbyFooter._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.LobbyFooter.setOldStyleViewFlag (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_footer.LobbyFooter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_footer.LobbyFooter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.LobbyFooter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotificationReceived (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotifiedMessagesCountChange (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__updateNotifiedMessagesCount (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._initialize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._PlatoonPresenter__getPlayerIndex (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._PlatoonPresenter__getTooltip (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._initialize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._onInPlatoonAction (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter._onUpdatePlatoon (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onArenaJoinFailure (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onDequeued (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onEnqueueError (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onEnqueued (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onKickedFromArena (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onKickedFromQueue (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.onUnitSizeChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_footer.PlatoonPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.PlatoonPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__onClick (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__onReferralStateChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._ServerInfoPresenter__onServersUpdate (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._ServerInfoPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._getColorBlindMode (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._setColorblindSettings (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_footer.ServerInfoPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__onServerSettingChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__updateBattleCount (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__updateSessionStats (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._onLoaded (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.SessionStatsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__onCountChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__updateVehicles (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_footer.VehicleComparePresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.lobby_footer.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_footer.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.lobby_footer.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.lobby_footer.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.lobby_footer.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.page.lobby_footer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.page.lobby_footer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.lobby_footer — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.page.lobby_footer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:29Z | runtime_introspection | Read-only REPL inventory: 175 symbols and 183 relationships.
