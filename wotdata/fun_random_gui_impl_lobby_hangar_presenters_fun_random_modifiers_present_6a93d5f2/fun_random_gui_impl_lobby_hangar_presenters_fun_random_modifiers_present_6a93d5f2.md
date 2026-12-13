# fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter runtime API

- Module: fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:24Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "FunRandomDomainTooltipView", 
    "FunRandomModifiersPresenter", 
    "FunSubModesWatcher", 
    "ModifiersPresenter", 
    "R", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView.getModifiersDataProvider

- Kind: method
- Signature: (subModesHolder, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_updateData", 
    "createToolTipContent", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter.getModifiersDataProvider

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ModifiersPresenter__invalidateModifiersDomains", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_updateData", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._ModifiersPresenter__invalidateModifiersDomains

- Kind: method
- Signature: (self, modifiersDomains)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView — INHERITS → battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomDomainTooltipView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModeHolder (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter._updateData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter — INHERITS → battle_modifiers.gui.impl.lobby.hangar.presenters.modifiers_presenter.ModifiersPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunRandomModifiersPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._ModifiersPresenter__invalidateModifiersDomains (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter._updateData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_modifiers_presenter.ModifiersPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:24Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 33 relationships.
