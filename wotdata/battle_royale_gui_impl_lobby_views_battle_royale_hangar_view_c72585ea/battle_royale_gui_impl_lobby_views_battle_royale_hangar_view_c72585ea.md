# battle_royale.gui.impl.lobby.views.battle_royale_hangar_view runtime API

- Module: battle_royale.gui.impl.lobby.views.battle_royale_hangar_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:45Z
- Symbols: 273
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "AccountStyles", 
    "AlertMessagePresenter", 
    "BattleRoyaleEventPresenter", 
    "BattleRoyaleHangarView", 
    "BattleRoyaleHangarWindow", 
    "BattleRoyaleUserMissionsPresenter", 
    "BattleRoyaleVehicleFiltersPresenter", 
    "BattleRoyaleVehiclesInventoryPresenter", 
    "BattleTypeSelectorPresenter", 
    "ClientSelectableCameraObject", 
    "EVENT_BUS_SCOPE", 
    "HangarSelectableLogic", 
    "HeaderPresenter", 
    "HeroTankPresenter", 
    "IBattleRoyaleController", 
    "IRoutableView", 
    "LoadoutContainerPresenter", 
    "LootboxEntryPointPresenter", 
    "MainMenuPresenter", 
    "R", 
    "REQ_CRITERIA", 
    "RouterModel", 
    "RoyaleCarouselFilter", 
    "SpaceInteractionPresenter", 
    "SubstateRouter", 
    "VIEW_ALIAS", 
    "VehiclesFilterComponent", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "absolute_import", 
    "app_getter", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "getMenuItems", 
    "logging", 
    "nextTick", 
    "showLobbyMenu", 
    "typing"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AccountStyles__onCacheResync", 
    "_AccountStyles__updateCriteria", 
    "_customizationService", 
    "_itemsCache", 
    "criteria", 
    "destroy", 
    "initialize", 
    "recalculate", 
    "vehiclesWith3DStyles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles._AccountStyles__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles._AccountStyles__updateCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.recalculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/account_styles.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.vehiclesWith3DStyles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AlertMessagePresenter__battleRoyaleController", 
    "_AlertMessagePresenter__lobbyContext", 
    "_AlertMessagePresenter__onChangeServer", 
    "_AlertMessagePresenter__update", 
    "_AlertMessagePresenter__updateBattleSchedule", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__onChangeServer

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__updateBattleSchedule

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleRoyaleEventPresenter__battleRoyaleController", 
    "_BattleRoyaleEventPresenter__lobbyContext", 
    "_BattleRoyaleEventPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._BattleRoyaleEventPresenter__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_royale_event_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_royale_event_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_royale_event_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_royale_event_presenter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleRoyaleHangarView__app", 
    "_BattleRoyaleHangarView__battleRoyalVehicleCriteria", 
    "_BattleRoyaleHangarView__createSelectableLogic", 
    "_BattleRoyaleHangarView__escapeHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_initialize", 
    "_onLoading", 
    "_onShown", 
    "_subscribe", 
    "_unsubscribe", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__battleRoyalVehicleCriteria

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__createSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__escapeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattleRoyaleHangarWindow__BACKGROUND_ALPHA", 
    "_BattleRoyaleHangarWindow__battleRoyale", 
    "_onReady"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/battle_royale_hangar_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BATTLE_ROYALE_WIDGET_ALIAS", 
    "_CHILDREN", 
    "_WIDGET_ALIAS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addChild"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter._addChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/user_missions_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleRoyaleVehicleFiltersPresenter__onCarouselSettingsChange", 
    "_BattleRoyaleVehicleFiltersPresenter__readSettings", 
    "_BattleRoyaleVehicleFiltersPresenter__settingsCore", 
    "_BattleRoyaleVehicleFiltersPresenter__updateCarousel", 
    "_BattleRoyaleVehicleFiltersPresenter__updateModel", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicle_filters_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__readSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicle_filters_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateCarousel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicle_filters_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicle_filters_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicle_filters_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicle_filters_presenter.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_BattleRoyaleVehiclesInventoryPresenter__brController", 
    "_BattleRoyaleVehiclesInventoryPresenter__customizationService", 
    "_BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus", 
    "_BattleRoyaleVehiclesInventoryPresenter__itemsCache", 
    "_BattleRoyaleVehiclesInventoryPresenter__onCacheResync", 
    "_BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle", 
    "_BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles", 
    "_BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged", 
    "_BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged", 
    "_BattleRoyaleVehiclesInventoryPresenter__rentalsCtrl", 
    "_BattleRoyaleVehiclesInventoryPresenter__setItem", 
    "_BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle", 
    "_BattleRoyaleVehiclesInventoryPresenter__setupVehicles", 
    "_BattleRoyaleVehiclesInventoryPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupVehicles

- Kind: method
- Signature: (self, model, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleTypeSelectorPresenter__addListeners", 
    "_BattleTypeSelectorPresenter__battleRoyaleController", 
    "_BattleTypeSelectorPresenter__onSelectTab", 
    "_BattleTypeSelectorPresenter__onSubModeUpdated", 
    "_BattleTypeSelectorPresenter__removeListeners", 
    "_BattleTypeSelectorPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSelectTab

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSubModeUpdated

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "clickedObject", 
      "cameraName", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HangarSelectableLogic__fade3DEntity", 
    "_HangarSelectableLogic__hangarSpace", 
    "_HangarSelectableLogic__highlight3DEntity", 
    "_HangarSelectableLogic__onMouseEnter", 
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCursorOver3dScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic", 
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
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HeaderPresenter__battleRoyaleController", 
    "_HeaderPresenter__itemsCache", 
    "_HeaderPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._HeaderPresenter__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/header_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/header_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/header_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/header_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/header_presenter.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HeroTankPresenter__clearMarkers", 
    "_HeroTankPresenter__fillHeroTank", 
    "_HeroTankPresenter__getCorrectedMarkerPosition", 
    "_HeroTankPresenter__itemsCache", 
    "_HeroTankPresenter__onCacheResync", 
    "_HeroTankPresenter__space", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/routable_view.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BATTLE_ROYALE_LOADOUT", 
    "_CHILDREN", 
    "_LoadoutContainerPresenter__onCurrentVehicleChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addChild", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._LoadoutContainerPresenter__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/loadout_panel_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._addChild

- Kind: method
- Signature: (self, posId, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/loadout_panel_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/loadout_panel_presenter.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/loadout_panel_presenter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_LootboxEntryPointPresenter__fillEventInfo", 
    "_LootboxEntryPointPresenter__getEnabled", 
    "_LootboxEntryPointPresenter__getEventExpireTime", 
    "_LootboxEntryPointPresenter__itemsCache", 
    "_LootboxEntryPointPresenter__lobbyContext", 
    "_LootboxEntryPointPresenter__lootBoxes", 
    "_LootboxEntryPointPresenter__onAvailabilityChanged", 
    "_LootboxEntryPointPresenter__onBoxesCountChanged", 
    "_LootboxEntryPointPresenter__onLootBoxesStatusChanged", 
    "_LootboxEntryPointPresenter__onServerSettingsChanged", 
    "_LootboxEntryPointPresenter__showMain", 
    "_LootboxEntryPointPresenter__updateBoxesCount", 
    "_LootboxEntryPointPresenter__updateTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/lootbox_entry_point_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_MainMenuPresenter__clansMenuItemExists", 
    "_MainMenuPresenter__lobbyContext", 
    "_MainMenuPresenter__onServerSettingsChanged", 
    "_MainMenuPresenter__removeClanIconFromMemory", 
    "_MainMenuPresenter__requestClanEmblem", 
    "_MainMenuPresenter__techTreeEventsListener", 
    "_MainMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_navigateTo", 
    "_onLoading", 
    "onClanEmblem32x32Received", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._navigateTo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "emblem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter", 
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
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/main_menu_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA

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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getRoute", 
    "navigateBack", 
    "navigateTo", 
    "setParams", 
    "setRoute"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.getRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.setParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.setRoute

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getFromServerStorage", 
    "_setCriteriaGroups"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter._getFromServerStorage

- Kind: method
- Signature: (self, defaultFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultFilters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/filter.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter._setCriteriaGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/filter.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fade3DEntityAndHideTT", 
    "_finalize", 
    "_getEvents", 
    "_highlight3DEntityAndShowTT", 
    "_onCursorOver3DScene", 
    "_onLoading", 
    "_onMoveSpace", 
    "onFade3DEntity", 
    "onHighlight3DEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._fade3DEntityAndHideTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._highlight3DEntityAndShowTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onCursorOver3DScene

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onMoveSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.onFade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.onHighlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/space_interaction_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehiclesFilterComponent__createVehiclesDict", 
    "_VehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_setCriteria", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._setCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/vehicles_filter_component.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent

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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl", 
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
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl", 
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
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view._logger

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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.app_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.getLobbyStateMachine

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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.getMenuItems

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
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/utils.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.nextTick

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

### battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.showLobbyMenu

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

- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles._AccountStyles__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles._AccountStyles__updateCriteria (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.destroy (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.recalculate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.criteria (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles.vehiclesWith3DStyles (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AccountStyles — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__onChangeServer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._AlertMessagePresenter__updateBattleSchedule (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.AlertMessagePresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._BattleRoyaleEventPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleEventPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__battleRoyalVehicleCriteria (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__createSelectableLogic (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__escapeHandler (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._onShown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._subscribe (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._unsubscribe (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView.getRouterModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView._BattleRoyaleHangarView__app (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarView — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow._onReady (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleHangarWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter._addChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleUserMissionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__onCarouselSettingsChange (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__readSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateCarousel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._BattleRoyaleVehicleFiltersPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehicleFiltersPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter._toModelItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleRoyaleVehiclesInventoryPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__addListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSelectTab (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSubModeUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__removeListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.BattleTypeSelectorPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.setState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject.state (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HangarSelectableLogic — INHERITS → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._HeaderPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeaderPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._getListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.HeroTankPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView.getRouterModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._LoadoutContainerPresenter__onCurrentVehicleChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._addChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LoadoutContainerPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__fillEventInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__getEventExpireTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onAvailabilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onBoxesCountChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onLootBoxesStatusChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__onServerSettingsChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__showMain (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateBoxesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._LootboxEntryPointPresenter__updateTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.LootboxEntryPointPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._navigateTo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.MainMenuPresenter — INHERITS → gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.getParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.getRoute (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.setParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel.setRoute (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RouterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter._getFromServerStorage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter._setCriteriaGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.RoyaleCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._fade3DEntityAndHideTT (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._highlight3DEntityAndShowTT (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onCursorOver3DScene (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter._onMoveSpace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.onFade3DEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.onHighlight3DEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SpaceInteractionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.isObservingState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter.onEnterState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._VehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent._setCriteria (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.destroy (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.criteria (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent.vehicles (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.VehiclesFilterComponent — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onClosed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl._onMinimize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.cascade (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.center (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.move (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.area (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl.windowModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view.app_getter — INHERITS → __builtin__.property (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view — IMPORTS → logging (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.battle_royale_hangar_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:45Z | runtime_introspection | Read-only REPL inventory: 273 symbols and 280 relationships.
