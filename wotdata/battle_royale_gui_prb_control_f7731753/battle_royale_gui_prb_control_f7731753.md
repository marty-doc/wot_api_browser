# battle_royale.gui.prb_control runtime API

- Module: battle_royale.gui.prb_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:02Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleRoyaleEventBanner", 
    "BattleRoyaleModeSelectorItem", 
    "BattleRoyaleSquadEntity", 
    "BattleRoyaleSquadEntryPoint", 
    "BattleRoyaleStorage", 
    "BattleRoyaleTournamentEntryPoint", 
    "EventBannersContainer", 
    "IBattleRoyaleTournamentController", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "StPatrickEventBanner", 
    "absolute_import", 
    "battleButtonTournamentReady", 
    "br_entity", 
    "br_tournament", 
    "currentHangarIsBattleRoyale", 
    "dependency", 
    "entities", 
    "isBattleRoyaleEntryPointAvailable", 
    "isStPatrickEntryPointAvailable", 
    "makeQueueName", 
    "registerBRPrebattles", 
    "registerBannerEntryPointValidator", 
    "registerBattleButtonManualControl", 
    "registerCustomizationHangarDecorator", 
    "registerEntryPoint", 
    "registerLegacyEntryPointByType", 
    "registerModeSelectorItem", 
    "registerPrbStorage", 
    "registerQueueEntity", 
    "registerUnitEntity", 
    "registerUnitEntryPoint", 
    "registerUnitEntryPointByType", 
    "storages"
  ]
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "NAME", 
    "_BattleRoyaleEventBanner__battleRoyaleController", 
    "_BattleRoyaleEventBanner__eventsService", 
    "_onUpdate", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner._onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/event_banner.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/event_banner.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/event_banner.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/event_banner.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/event_banner.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/event_banner.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleEventBanner"
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_BattleRoyaleModeSelectorItem__battleRoyaleController", 
    "_BattleRoyaleModeSelectorItem__brProgression", 
    "_BattleRoyaleModeSelectorItem__fillViewModel", 
    "_BattleRoyaleModeSelectorItem__fillWidgetData", 
    "_BattleRoyaleModeSelectorItem__onTimerTick", 
    "_BattleRoyaleModeSelectorItem__onUpdate", 
    "_BattleRoyaleModeSelectorItem__resetViewModel", 
    "_CARD_VISUAL_TYPE", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_isNewLabelVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "_setModeDescription", 
    "getExtendedCalendarTooltip", 
    "handleInfoPageClick", 
    "hasExtendedCalendarTooltip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__fillWidgetData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__onTimerTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__resetViewModel

- Kind: method
- Signature: (vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._isNewLabelVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._setModeDescription

- Kind: method
- Signature: (self, modeStrings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modeStrings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.getExtendedCalendarTooltip

- Kind: method
- Signature: (self, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.handleInfoPageClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/mode_selector/items/battle_royale_mode_selector_item.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.hasExtendedCalendarTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

### battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem"
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleRoyaleSquadEntity__battleRoyaleController", 
    "_VALID_RESTRICTIONS", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_showUnitActionNames", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "isVehiclesReadyToBattle", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity"
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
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
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.isVehiclesReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/squad/entity.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_determineSelection"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### battle_royale.gui.prb_control.BattleRoyaleStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/storages/battle_royale_storage.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BattleRoyaleTournamentEntryPoint__battleRoyaleTournamentController", 
    "join"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

### battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/legacy/entity.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.prb_control.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer"
}

### battle_royale.gui.prb_control.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isChangingToBattleRoyaleHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "participants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.prb_control.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### battle_royale.gui.prb_control.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### battle_royale.gui.prb_control.StPatrickEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NAME", 
    "_onUpdate", 
    "borderColor", 
    "inProgressDescription", 
    "introDescription"
  ], 
  "bases": [
    "battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner"
  ]
}

### battle_royale.gui.prb_control.StPatrickEventBanner._onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.StPatrickEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/st_patrick_banner.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.StPatrickEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.StPatrickEventBanner"
}

### battle_royale.gui.prb_control.StPatrickEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.StPatrickEventBanner"
}

### battle_royale.gui.prb_control.StPatrickEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.StPatrickEventBanner"
}

### battle_royale.gui.prb_control.battleButtonTournamentReady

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

### battle_royale.gui.prb_control.currentHangarIsBattleRoyale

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

### battle_royale.gui.prb_control.isBattleRoyaleEntryPointAvailable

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

### battle_royale.gui.prb_control.isStPatrickEntryPointAvailable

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

### battle_royale.gui.prb_control.makeQueueName

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerBRPrebattles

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
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/__init__.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerBannerEntryPointValidator

- Kind: function
- Signature: (alias, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "alias", 
      "validator"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerBattleButtonManualControl

- Kind: function
- Signature: (queueType, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "handler"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerCustomizationHangarDecorator

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "handler"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionName", 
      "entryPointCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerLegacyEntryPointByType

- Kind: function
- Signature: (pbrType, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pbrType", 
      "entryPointCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerModeSelectorItem

- Kind: function
- Signature: (prbActionName, itemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prbActionName", 
      "itemCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerPrbStorage

- Kind: function
- Signature: (name, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "storage"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerQueueEntity

- Kind: function
- Signature: (queueType, queueCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "queueCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerUnitEntity

- Kind: function
- Signature: (pbrType, entityCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pbrType", 
      "entityCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerUnitEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionName", 
      "entryPointCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.registerUnitEntryPointByType

- Kind: function
- Signature: (pbrType, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pbrType", 
      "entryPointCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 315, 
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

- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleEventBanner._onUpdate (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleEventBanner.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleEventBanner.onAppear (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleEventBanner.onClick (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleEventBanner.onDisappear (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleEventBanner.prepare (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleEventBanner.bannerState (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleEventBanner.borderColor (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleEventBanner.inProgressDescription (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleEventBanner.introDescription (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleEventBanner.isMode (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleEventBanner.playAppearAnim (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleEventBanner.timerValue (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__fillViewModel (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__fillWidgetData (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__onTimerTick (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__onUpdate (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._BattleRoyaleModeSelectorItem__resetViewModel (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._getIsDisabled (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._isNewLabelVisible (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._onDisposing (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._onInitializing (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem._setModeDescription (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.getExtendedCalendarTooltip (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.hasExtendedCalendarTooltip (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem.viewModel (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createActionsHandler (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity._createScheduler (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity._goToHangar (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity.getQueueType (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntity.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — DECLARES_PROPERTY → battle_royale.gui.prb_control.BattleRoyaleSquadEntity._showUnitActionNames (Runtime property descriptor)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint._doCreate (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleSquadEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleStorage — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleStorage._determineSelection (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.BattleRoyaleTournamentEntryPoint — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.EventBannersContainer — DECLARES_METHOD → battle_royale.gui.prb_control.EventBannersContainer.getEventBanner (Runtime class dictionary)
- battle_royale.gui.prb_control.EventBannersContainer — DECLARES_METHOD → battle_royale.gui.prb_control.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- battle_royale.gui.prb_control.EventBannersContainer — DECLARES_METHOD → battle_royale.gui.prb_control.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- battle_royale.gui.prb_control.EventBannersContainer — DECLARES_METHOD → battle_royale.gui.prb_control.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- battle_royale.gui.prb_control.EventBannersContainer — DECLARES_PROPERTY → battle_royale.gui.prb_control.EventBannersContainer.events (Runtime property descriptor)
- battle_royale.gui.prb_control.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.IBattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.StPatrickEventBanner — DECLARES_METHOD → battle_royale.gui.prb_control.StPatrickEventBanner._onUpdate (Runtime class dictionary)
- battle_royale.gui.prb_control.StPatrickEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.StPatrickEventBanner.borderColor (Runtime property descriptor)
- battle_royale.gui.prb_control.StPatrickEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.StPatrickEventBanner.inProgressDescription (Runtime property descriptor)
- battle_royale.gui.prb_control.StPatrickEventBanner — DECLARES_PROPERTY → battle_royale.gui.prb_control.StPatrickEventBanner.introDescription (Runtime property descriptor)
- battle_royale.gui.prb_control.StPatrickEventBanner — INHERITS → battle_royale.gui.impl.lobby.views.event_banner.BattleRoyaleEventBanner (Runtime class __bases__)
- battle_royale.gui.prb_control — IMPORTS → battle_royale.gui.prb_control.entities (Runtime module namespace reference)
- battle_royale.gui.prb_control — IMPORTS → battle_royale.gui.prb_control.entities.regular.pre_queue.entity (Runtime module namespace reference)
- battle_royale.gui.prb_control — IMPORTS → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity (Runtime module namespace reference)
- battle_royale.gui.prb_control — IMPORTS → battle_royale.gui.prb_control.storages (Runtime module namespace reference)
- battle_royale.gui.prb_control — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:02Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 81 relationships.
