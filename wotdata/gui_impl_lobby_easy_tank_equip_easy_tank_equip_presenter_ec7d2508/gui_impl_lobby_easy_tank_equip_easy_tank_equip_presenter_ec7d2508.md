# gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter runtime API

- Module: gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:51Z
- Symbols: 365
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "AsyncReturn", 
    "BackportTooltipWindow", 
    "BaseCard", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CardInfo", 
    "CloseConfirmatorsHelper", 
    "ConsumablesCard", 
    "ConsumablesDataProvider", 
    "CrewCard", 
    "CrewDataProvider", 
    "Currency", 
    "EasyTankEquipApplyProcessor", 
    "EasyTankEquipBottomContent", 
    "EasyTankEquipLogger", 
    "EasyTankEquipParamContext", 
    "EasyTankEquipParamsPresenter", 
    "EasyTankEquipPresenter", 
    "EasyTankEquipViewModel", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_TO_PROPOSAL_MAP", 
    "IAppLoader", 
    "IEasyTankEquipController", 
    "IItemsCache", 
    "LOGGING_ITEMS_MAP", 
    "NamedTuple", 
    "OptDevicesCard", 
    "OptDevicesDataProvider", 
    "OrderedDict", 
    "PROVIDERS_PRIORITIES_MAP", 
    "ProposalModel", 
    "ProposalType", 
    "R", 
    "ShellsCard", 
    "ShellsDataProvider", 
    "StylesCard", 
    "StylesDataProvider", 
    "TYPE_CHECKING", 
    "TooltipConstants", 
    "Type", 
    "ViewComponent", 
    "ZERO_MONEY", 
    "_EasyTankEquipCloseConfirmatorsHelper", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "args2params", 
    "await_callback", 
    "createTooltipData", 
    "decorators", 
    "dependency", 
    "factory", 
    "g_currentVehicle", 
    "g_easyTankEquipCopyVehicle", 
    "logging", 
    "pushMessagesFromResult", 
    "shared_events", 
    "showHangar", 
    "weakref", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BaseCard__fillPresetsModels", 
    "_BaseCard__fillProposalModel", 
    "_getEvents", 
    "_getPreset", 
    "_onPresetsUpdated", 
    "_onPricesUpdated", 
    "_onSelect", 
    "_onSwitchPreset", 
    "finalize", 
    "initialize", 
    "updateModel", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._BaseCard__fillPresetsModels

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._BaseCard__fillProposalModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onPresetsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onPricesUpdated

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onSwitchPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/base_card.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CardInfo(card, model)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "card", 
    "model"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CardInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CardInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo.card

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CloseConfirmatorsHelper__closeConfirmator", 
    "_CloseConfirmatorsHelper__confirmEvent", 
    "_CloseConfirmatorsHelper__confirmHeaderNavigation", 
    "_CloseConfirmatorsHelper__confirmPlatoonCreation", 
    "_addPlatoonCreationConfirmator", 
    "_deletePlatoonCreationConfirmator", 
    "_lobbyContext", 
    "getRestrictedEvents", 
    "getRestrictedGuiImplViews", 
    "getRestrictedSfViews", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._addPlatoonCreationConfirmator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedGuiImplViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedSfViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.start

- Kind: method
- Signature: (self, closeConfirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "closeConfirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/consumables_card.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "DEFAULT_CONFIG", 
    "PRESETS_ORDER", 
    "REPLACE_CONSUMABLES_MAP", 
    "_ConsumablesDataProvider__addBuiltInConsumables", 
    "_ConsumablesDataProvider__cutPresetItems", 
    "_ConsumablesDataProvider__getConsumable", 
    "_ConsumablesDataProvider__getConsumablesPresetInfo", 
    "_ConsumablesDataProvider__getConsumablesPresetItems", 
    "_ConsumablesDataProvider__getConsumablesPresetsConfig", 
    "_ConsumablesDataProvider__getPresetsInfo", 
    "_ConsumablesDataProvider__getSlotInfo", 
    "_ConsumablesDataProvider__isConsumablesPresetInstalled", 
    "_ConsumablesDataProvider__itemsCache", 
    "_ConsumablesDataProvider__removeDuplicatePresets", 
    "_ConsumablesDataProvider__replaceConsumables", 
    "_ConsumablesDataProvider__setConsumablesPresets", 
    "_ConsumablesDataProvider__sortPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "saveAccountSettings", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__addBuiltInConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__cutPresetItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasBuiltIn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumable

- Kind: method
- Signature: (self, itemTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetInfo

- Kind: method
- Signature: (self, presetType, consumables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "presetType", 
      "consumables"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetItems

- Kind: method
- Signature: (self, consumables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumables"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getPresetsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getSlotInfo

- Kind: method
- Signature: (self, consumable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__isConsumablesPresetInstalled

- Kind: method
- Signature: (self, consumables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumables"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__removeDuplicatePresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__replaceConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__setConsumablesPresets

- Kind: method
- Signature: (self, presetConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__sortPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/consumables_data_provider.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getPreset", 
    "_onPricesUpdated"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/crew_card.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard._onPricesUpdated

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/crew_card.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "EXPERIENCED_PRESET_NUMBER", 
    "NEW_CREW_PRESET_NUMBER", 
    "NEW_TANKMAN_INV_ID", 
    "PRESET_INDEXES", 
    "_CrewDataProvider__getExperiencedTankmen", 
    "_CrewDataProvider__getFilterByTankmanRoleCriteria", 
    "_CrewDataProvider__getFreeBerthsCount", 
    "_CrewDataProvider__getInitialFilterCriteria", 
    "_CrewDataProvider__getInventoryTankmen", 
    "_CrewDataProvider__getPresetInfo", 
    "_CrewDataProvider__getSortedTankmen", 
    "_CrewDataProvider__getSortedTankmenByRoles", 
    "_CrewDataProvider__getSortedTankmenForTTC", 
    "_CrewDataProvider__getTankmanCandidateForRole", 
    "_CrewDataProvider__hasNotSuitableTankmen", 
    "_CrewDataProvider__isEnoughBunksForPreset", 
    "_CrewDataProvider__isExperiencedPresetNeeded", 
    "_CrewDataProvider__isExperiencedTankmenPresetInstalled", 
    "_CrewDataProvider__itemsCache", 
    "_CrewDataProvider__itemsFactory", 
    "_CrewDataProvider__setTankmenForApplying", 
    "_CrewDataProvider__setTankmenPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getExperiencedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getFilterByTankmanRoleCriteria

- Kind: method
- Signature: (self, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanRole"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getFreeBerthsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getInitialFilterCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getInventoryTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getPresetInfo

- Kind: method
- Signature: (self, installed, presetType, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "installed", 
      "presetType", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmen

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmenByRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmenForTTC

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getTankmanCandidateForRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sortedTankmenByRating", 
      "experiencedTankmen", 
      "tankmanInVehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__hasNotSuitableTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isEnoughBunksForPreset

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isExperiencedPresetNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isExperiencedTankmenPresetInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__setTankmenForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__setTankmenPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/crew_data_provider.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_EasyTankEquipApplyProcessor__getApplyingConsumables", 
    "_EasyTankEquipApplyProcessor__getApplyingOptDevices", 
    "_EasyTankEquipApplyProcessor__getApplyingShells", 
    "_EasyTankEquipApplyProcessor__getApplyingStyle", 
    "_EasyTankEquipApplyProcessor__getEasyTankEquipData", 
    "_EasyTankEquipApplyProcessor__getOptDevicesForDemountKit", 
    "_EasyTankEquipApplyProcessor__getOptDevicesFreeDemount", 
    "_EasyTankEquipApplyProcessor__successHandlerForDemountedOptDevices", 
    "_EasyTankEquipApplyProcessor__successHandlerForEqs", 
    "_EasyTankEquipApplyProcessor__successHandlerForOptDevices", 
    "_EasyTankEquipApplyProcessor__successHandlerForShells", 
    "_EasyTankEquipApplyProcessor__successHandlerForStyle", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingOptDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getEasyTankEquipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesForDemountKit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesFreeDemount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForDemountedOptDevices

- Kind: method
- Signature: (self, demountedOptDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "demountedOptDevices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForEqs

- Kind: method
- Signature: (self, eqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForOptDevices

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForShells

- Kind: method
- Signature: (self, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shells"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForStyle

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EasyTankEquipBottomContent__getSelectedPresets", 
    "finalize", 
    "getTotalPrice", 
    "initialize", 
    "update", 
    "updatePrices"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent._EasyTankEquipBottomContent__getSelectedPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.getTotalPrice

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.updatePrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_deal_panel.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IDS_KEY", 
    "PRESET_NUMBER_KEY", 
    "STATUS_KEY", 
    "createCardInfo", 
    "onCancel", 
    "onSwapSlots", 
    "onSwitchPreset", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.createCardInfo

- Kind: method
- Signature: (self, status, presetNumber, ids)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "status", 
      "presetNumber", 
      "ids"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onSwapSlots

- Kind: method
- Signature: (self, proposalType, isDndUsed, firstSlotNumber, secondSlotNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proposalType", 
      "isDndUsed", 
      "firstSlotNumber", 
      "secondSlotNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onSwitchPreset

- Kind: method
- Signature: (self, proposalType, fromPresetNumber, toPresetNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proposalType", 
      "fromPresetNumber", 
      "toPresetNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onViewClose

- Kind: method
- Signature: (self, isApplyBtnClicked, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isApplyBtnClicked", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onViewOpen

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/easy_tank_equip/loggers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem", 
    "getBonusExtractor", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarParamContext"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.getBonusExtractor

- Kind: method
- Signature: (self, vehicle, bonuses, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonuses", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter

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
    "_finalize", 
    "_getAdvancedParamTooltip", 
    "_getChangedVehicle", 
    "_getComparator", 
    "_getTooltipID", 
    "_getVehicle", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "_onCacheResync", 
    "_onIgrTypeChanged"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getAdvancedParamTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getChangedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getTooltipID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._onCacheResync

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._onIgrTypeChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/vehicle_params_view.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_EasyTankEquipPresenter__appLoader", 
    "_EasyTankEquipPresenter__apply", 
    "_EasyTankEquipPresenter__applyCrew", 
    "_EasyTankEquipPresenter__applyEasyTankEquipPresets", 
    "_EasyTankEquipPresenter__clear", 
    "_EasyTankEquipPresenter__clearProposal", 
    "_EasyTankEquipPresenter__closeConfirmator", 
    "_EasyTankEquipPresenter__createSpecialTooltip", 
    "_EasyTankEquipPresenter__easyTankEquipCtrl", 
    "_EasyTankEquipPresenter__finalizeBottomContent", 
    "_EasyTankEquipPresenter__finalizeCards", 
    "_EasyTankEquipPresenter__finalizeProviders", 
    "_EasyTankEquipPresenter__getCardsLogInfo", 
    "_EasyTankEquipPresenter__getCrewPresetDataForApplying", 
    "_EasyTankEquipPresenter__getPresetsDataForApplying", 
    "_EasyTankEquipPresenter__initializeBottomContent", 
    "_EasyTankEquipPresenter__initializeCards", 
    "_EasyTankEquipPresenter__initializeProviders", 
    "_EasyTankEquipPresenter__itemsCache", 
    "_EasyTankEquipPresenter__onClose", 
    "_EasyTankEquipPresenter__onDealPanelCancelled", 
    "_EasyTankEquipPresenter__onDealPanelConfirmed", 
    "_EasyTankEquipPresenter__onExit", 
    "_EasyTankEquipPresenter__onInventoryUpdate", 
    "_EasyTankEquipPresenter__onItemsCacheSyncCompleted", 
    "_EasyTankEquipPresenter__onMoneyUpdated", 
    "_EasyTankEquipPresenter__onSelectProposal", 
    "_EasyTankEquipPresenter__onSettingsChange", 
    "_EasyTankEquipPresenter__onSwapSlots", 
    "_EasyTankEquipPresenter__onSwitchPreset", 
    "_EasyTankEquipPresenter__saveAccountSettings", 
    "_EasyTankEquipPresenter__update", 
    "_EasyTankEquipPresenter__updateCardsBalances", 
    "_EasyTankEquipPresenter__updateDealPanelPrices", 
    "_EasyTankEquipPresenter__updateTTC", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "copyVehicle", 
    "createToolTip", 
    "onEntered", 
    "onExit", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__apply

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew

- Kind: method
- Signature: (self, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crew"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip

- Kind: method
- Signature: (self, tooltipId, specialArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tooltipId", 
      "specialArgs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.copyVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.onEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "consumablesProposal", 
    "crewProposal", 
    "dealPanel", 
    "getConsumablesProposalType", 
    "getCrewProposalType", 
    "getDealPanelType", 
    "getOptDevicesProposalType", 
    "getShellsProposalType", 
    "getStyleProposalType", 
    "onClose", 
    "onSelectProposal", 
    "onSwapSlots", 
    "onSwitchPreset", 
    "optDevicesProposal", 
    "shellsProposal", 
    "styleProposal"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/easy_tank_equip_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.consumablesProposal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.crewProposal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getConsumablesProposalType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/easy_tank_equip_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getCrewProposalType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/easy_tank_equip_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/easy_tank_equip_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getOptDevicesProposalType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/easy_tank_equip_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getShellsProposalType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/easy_tank_equip_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getStyleProposalType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/easy_tank_equip_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.optDevicesProposal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.shellsProposal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.styleProposal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.GUI_ITEM_TYPE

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/opt_devices_card.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_OptDevicesDataProvider__easyTankEquipController", 
    "_OptDevicesDataProvider__getAdvancedOptDevices", 
    "_OptDevicesDataProvider__getDemountNotPossiblePresetInfo", 
    "_OptDevicesDataProvider__getInstalledPresetInfo", 
    "_OptDevicesDataProvider__getOptDeviceIndex", 
    "_OptDevicesDataProvider__getOptDevices", 
    "_OptDevicesDataProvider__getOptDevicesForDemount", 
    "_OptDevicesDataProvider__getOptDevicesPresetInfo", 
    "_OptDevicesDataProvider__getOptDevicesPresetItems", 
    "_OptDevicesDataProvider__getPresetsInfo", 
    "_OptDevicesDataProvider__getSlotInfo", 
    "_OptDevicesDataProvider__getStandardOptDevices", 
    "_OptDevicesDataProvider__installOptDevices", 
    "_OptDevicesDataProvider__isAdvancedPresetNeeded", 
    "_OptDevicesDataProvider__isOptDevicesPresetInstalled", 
    "_OptDevicesDataProvider__isStandardPresetNeeded", 
    "_OptDevicesDataProvider__itemsCache", 
    "_OptDevicesDataProvider__setOptDevicesPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "isCurrentPresetDisableReasonChanged", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getAdvancedOptDevices

- Kind: method
- Signature: (self, optDevicesTags, standardOptDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "optDevicesTags", 
      "standardOptDevices"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getDemountNotPossiblePresetInfo

- Kind: method
- Signature: (presetType, presetItems, demountItemsPrice, demountKits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "presetType", 
      "presetItems", 
      "demountItemsPrice", 
      "demountKits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getInstalledPresetInfo

- Kind: method
- Signature: (self, presetType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDeviceIndex

- Kind: method
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevices

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesForDemount

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetInfo

- Kind: method
- Signature: (self, presetType, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "presetType", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetItems

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getPresetsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getSlotInfo

- Kind: method
- Signature: (self, optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getStandardOptDevices

- Kind: method
- Signature: (self, optDevicesTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevicesTags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__installOptDevices

- Kind: method
- Signature: (self, devices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "devices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__isAdvancedPresetNeeded

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__isOptDevicesPresetInstalled

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__isStandardPresetNeeded

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__setOptDevicesPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.isCurrentPresetDisableReasonChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/opt_devices_data_provider.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.PROVIDERS_PRIORITIES_MAP

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "getDisableReason", 
    "getPresetIndex", 
    "getPresets", 
    "getPresetsType", 
    "getSelected", 
    "setDisableReason", 
    "setPresetIndex", 
    "setPresets", 
    "setSelected"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel", 
    "typing.Generic"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getDisableReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresetIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresetsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setDisableReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setPresetIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setPresets

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/common/proposal_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONSUMABLES", 
    "CREW", 
    "NONE", 
    "OPT_DEVICES", 
    "SHELLS", 
    "STYLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/shells_card.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ShellsDataProvider__easyTankEquipCtrl", 
    "_ShellsDataProvider__getAdvancedShells", 
    "_ShellsDataProvider__getMechanics", 
    "_ShellsDataProvider__getPresetsInfo", 
    "_ShellsDataProvider__getShellsPresetInfo", 
    "_ShellsDataProvider__getShellsPresetItems", 
    "_ShellsDataProvider__getSlotInfo", 
    "_ShellsDataProvider__isShellsPresetInstalled", 
    "_ShellsDataProvider__setShellsPresets", 
    "_ShellsDataProvider__sortPresetByAnother", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "saveAccountSettings", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getAdvancedShells

- Kind: method
- Signature: (self, shells, clipSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shells", 
      "clipSize"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getMechanics

- Kind: method
- Signature: (self, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shell"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getPresetsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getShellsPresetInfo

- Kind: method
- Signature: (self, presetType, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "presetType", 
      "shells"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getShellsPresetItems

- Kind: method
- Signature: (self, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shells"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getSlotInfo

- Kind: method
- Signature: (self, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shell"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__isShellsPresetInstalled

- Kind: method
- Signature: (self, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shells"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__setShellsPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__sortPresetByAnother

- Kind: method
- Signature: (shells, sampleShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shells", 
      "sampleShells"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/shells_data_provider.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard._getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/cards/styles_card.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "PRESETS_COUNT", 
    "_StylesDataProvider__applyCamouflageTTC", 
    "_StylesDataProvider__c11nService", 
    "_StylesDataProvider__eventsCache", 
    "_StylesDataProvider__getAvailableStyles", 
    "_StylesDataProvider__getPresetsInfo", 
    "_StylesDataProvider__getRandomStyles", 
    "_StylesDataProvider__getStyleRequestData", 
    "_StylesDataProvider__getStylesPresetInfo", 
    "_StylesDataProvider__isStyleInstalled", 
    "_StylesDataProvider__setStylesPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__applyCamouflageTTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getAvailableStyles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getPresetsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getRandomStyles

- Kind: method
- Signature: (styles, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "styles", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getStyleRequestData

- Kind: method
- Signature: (self, vehicle, vehicleCD, style, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehicleCD", 
      "style", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getStylesPresetInfo

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__isStyleInstalled

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__setStylesPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR_MODULE", 
    "PRICE_DISCOUNT", 
    "TANKMAN", 
    "TECH_MAIN_SHELL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/tooltip_constants.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent", 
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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper.start

- Kind: method
- Signature: (self, closeConfirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "closeConfirmator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._logger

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.adisp_async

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.adisp_process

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.g_currentVehicle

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.pushMessagesFromResult

- Kind: function
- Signature: (resultMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resultMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.showHangar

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
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._make (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._replace (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo.card (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo.model (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedGuiImplViews (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedSfViews (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.start (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.stop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__addBuiltInConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__cutPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumable (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetsConfig (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__isConsumablesPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__removeDuplicatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__replaceConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__setConsumablesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__sortPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getExperiencedTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getFilterByTankmanRoleCriteria (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getFreeBerthsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getInventoryTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmenByRoles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmenForTTC (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getTankmanCandidateForRole (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__hasNotSuitableTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isEnoughBunksForPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isExperiencedPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isExperiencedTankmenPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__setTankmenForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__setTankmenPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingShells (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingStyle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getEasyTankEquipData (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesForDemountKit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesFreeDemount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForDemountedOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForEqs (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForShells (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForStyle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._errorHandler (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._request (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._successHandler (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent._EasyTankEquipBottomContent__getSelectedPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.updatePrices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.createCardInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onCancel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onViewClose (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onViewOpen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.buildItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.getBonusExtractor (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.getComparator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext — INHERITS → gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getChangedVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getTooltipID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._onIgrTypeChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__apply (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.onEntered (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.onExit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.copyVehicle (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getConsumablesProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getCrewProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getOptDevicesProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getShellsProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getStyleProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.consumablesProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.crewProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.optDevicesProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.shellsProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.styleProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController.config (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getAdvancedOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getDemountNotPossiblePresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getInstalledPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDeviceIndex (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesForDemount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getStandardOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__installOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__isAdvancedPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__isOptDevicesPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__isStandardPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__setOptDevicesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getDisableReason (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresetIndex (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresetsType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getSelected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setDisableReason (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setPresetIndex (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setSelected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel — INHERITS → typing.Generic (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getAdvancedShells (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getMechanics (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getShellsPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getShellsPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__isShellsPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__setShellsPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__sortPresetByAnother (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard — INHERITS → gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__applyCamouflageTTC (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getAvailableStyles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getRandomStyles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getStyleRequestData (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getStylesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__setStylesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Type — INHERITS → typing.Generic (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper.start (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper.stop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper — INHERITS → gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — EXPOSES_RUNTIME_INSTANCE → BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:51Z | runtime_introspection | Read-only REPL inventory: 365 symbols and 362 relationships.
