# comp7_light.gui.impl.lobby.page.lobby_footer runtime API

- Module: comp7_light.gui.impl.lobby.page.lobby_footer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:14Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.page.lobby_footer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ChatsPresenter", 
    "Comp7LightLobbyFooter", 
    "Comp7LightPlatoonPresenter", 
    "ContactsListPresenter", 
    "LobbyFooter", 
    "NotificationsCenterPresenter", 
    "R", 
    "ReferralProgramPresenter", 
    "ServerInfoPresenter", 
    "SessionStatsPresenter", 
    "VehicleComparePresenter", 
    "absolute_import"
  ]
}

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter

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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__getChannelsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onChatsAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onDeleteMessageAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onViewMessageAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowAnchorPositionUpdated

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowMinimize

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowPopulate

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__requestChange

- Kind: method
- Signature: (self, clientID, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter"
}

### comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightLobbyFooter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initChildren"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_footer.LobbyFooter"
  ]
}

### comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightLobbyFooter._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightLobbyFooter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/lobby_footer.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7LightPlatoonPresenter__comp7LightController", 
    "_Comp7LightPlatoonPresenter__platoonController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onInventoryUpdate"
  ], 
  "bases": [
    "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
  ]
}

### comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter._onInventoryUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/page/comp7_light_platoon_presenter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter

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

### comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUserActionReceived

- Kind: method
- Signature: (self, actionID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUserStatusUpdated

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__updateContactsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter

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

### comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter._LobbyFooter__showLobbyMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter.setOldStyleViewFlag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter"
}

### comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter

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

### comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotificationReceived

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotifiedMessagesCountChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__updateNotifiedMessagesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter"
}

### comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter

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

### comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__onReferralStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter"
}

### comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter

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

### comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._ServerInfoPresenter__onServersUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._ServerInfoPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._getColorBlindMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._setColorblindSettings

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter"
}

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter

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

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__updateBattleCount

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__updateSessionStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter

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

### comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__onCountChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__updateVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter", 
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

### comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__getChannelsList (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onChatsAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onDeleteMessageAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onServerSettingChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onViewMessageAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowAnchorPositionUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowMinimize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__onWindowPopulate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__requestChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._ChatsPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_footer.ChatsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightLobbyFooter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightLobbyFooter._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightLobbyFooter — INHERITS → gui.impl.lobby.page.lobby_footer.LobbyFooter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter._onInventoryUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.Comp7LightPlatoonPresenter — INHERITS → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUserActionReceived (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUserStatusUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__onUsersListReceived (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._ContactsListPresenter__updateContactsCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ContactsListPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter._LobbyFooter__showLobbyMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter._getPopOverLayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter.setOldStyleViewFlag (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.LobbyFooter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotificationReceived (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotifiedMessagesCountChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._NotificationsCenterPresenter__updateNotifiedMessagesCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_footer.NotificationsCenterPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__onClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__onReferralStateChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._ReferralProgramPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_footer.ReferralProgramPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._ServerInfoPresenter__onServersUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._ServerInfoPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._getColorBlindMode (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter._setColorblindSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_footer.ServerInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__onCacheResync (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__onServerSettingChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__updateBattleCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._SessionStatsPresenter__updateSessionStats (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._onLoaded (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.SessionStatsPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__onCountChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__updateIsEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._VehicleComparePresenter__updateVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.lobby_footer.VehicleComparePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:14Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 78 relationships.
