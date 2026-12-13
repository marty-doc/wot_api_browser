# Static script analysis

- Source: scripts/client/battle_royale/gui/impl/lobby/tooltips/proxy_currency_tooltip_view.py
- Source type: loose
- Package: 
- SHA-1: 15109d2813ece77bc0e2c967289949343c6ae2b3
- Status: **SOURCE_PARSED**
- Module: proxy_currency_tooltip_view

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ProxyCurrencyTooltipView — class (line 9)
  - Bases: ViewImpl
- ProxyCurrencyTooltipView.__init__ — method (line 11)
  - Arguments: self
- ProxyCurrencyTooltipView.__init__.settings — assignment (line 12)
- ProxyCurrencyTooltipView.viewModel — property (line 16)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ProxyCurrencyTooltipView._onLoading — method (line 20)
  - Arguments: self

## Imports and inheritance

- proxy_currency_tooltip_view -> __future__ (IMPORTS, line 2)
- proxy_currency_tooltip_view -> battle_royale.gui.impl.gen.view_models.views.lobby.enums (IMPORTS, line 3)
- proxy_currency_tooltip_view -> battle_royale.gui.impl.gen.view_models.views.lobby.tooltips.proxy_currency_tooltip_view_model (IMPORTS, line 4)
- proxy_currency_tooltip_view -> frameworks.wulf (IMPORTS, line 5)
- proxy_currency_tooltip_view -> gui.impl.gen (IMPORTS, line 6)
- proxy_currency_tooltip_view -> gui.impl.pub (IMPORTS, line 7)
- proxy_currency_tooltip_view.ProxyCurrencyTooltipView -> ViewImpl (INHERITS, line 9)

## Function and method calls

- ProxyCurrencyTooltipView.__init__ -> ViewSettings (line 12)
- ProxyCurrencyTooltipView.__init__ -> R.views.battle_royale.mono.lobby.tooltips.proxy_currency_tooltip (line 12)
- ProxyCurrencyTooltipView.__init__ -> ProxyCurrencyTooltipViewModel (line 13)
- ProxyCurrencyTooltipView.__init__ -> super().__init__ (line 14)
- ProxyCurrencyTooltipView.__init__ -> super (line 14)
- ProxyCurrencyTooltipView.viewModel -> super().getViewModel (line 18)
- ProxyCurrencyTooltipView.viewModel -> super (line 18)
- ProxyCurrencyTooltipView._onLoading -> super()._onLoading (line 21)
- ProxyCurrencyTooltipView._onLoading -> super (line 21)
- ProxyCurrencyTooltipView._onLoading -> self.viewModel.transaction (line 22)
- ProxyCurrencyTooltipView._onLoading -> tx.setCoinType (line 23)

## Attribute access

- R.views.battle_royale.mono.lobby.tooltips.proxy_currency_tooltip [LOAD] (line 12)
- R.views.battle_royale.mono.lobby.tooltips [LOAD] (line 12)
- R.views.battle_royale.mono.lobby [LOAD] (line 12)
- R.views.battle_royale.mono [LOAD] (line 12)
- R.views.battle_royale [LOAD] (line 12)
- R.views [LOAD] (line 12)
- settings.model [STORE] (line 13)
- super().__init__ [LOAD] (line 14)
- super().getViewModel [LOAD] (line 18)
- super()._onLoading [LOAD] (line 21)
- self.viewModel.transaction [LOAD] (line 22)
- self.viewModel [LOAD] (line 22)
- tx.setCoinType [LOAD] (line 23)
- CoinType.STPCOIN [LOAD] (line 23)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ProxyCurrencyTooltipView.__init__ (line 13)
- RETURN in ProxyCurrencyTooltipView.viewModel (line 18)
- WITH in ProxyCurrencyTooltipView._onLoading (line 22)

## Name references

- ViewSettings in ProxyCurrencyTooltipView.__init__ (line 12)
- R in ProxyCurrencyTooltipView.__init__ (line 12)
- settings in ProxyCurrencyTooltipView.__init__ (line 13)
- ProxyCurrencyTooltipViewModel in ProxyCurrencyTooltipView.__init__ (line 13)
- super in ProxyCurrencyTooltipView.__init__ (line 14)
- ProxyCurrencyTooltipView in ProxyCurrencyTooltipView.__init__ (line 14)
- self in ProxyCurrencyTooltipView.__init__ (line 14)
- settings in ProxyCurrencyTooltipView.__init__ (line 14)
- super in ProxyCurrencyTooltipView.viewModel (line 18)
- ProxyCurrencyTooltipView in ProxyCurrencyTooltipView.viewModel (line 18)
- self in ProxyCurrencyTooltipView.viewModel (line 18)
- super in ProxyCurrencyTooltipView._onLoading (line 21)
- ProxyCurrencyTooltipView in ProxyCurrencyTooltipView._onLoading (line 21)
- self in ProxyCurrencyTooltipView._onLoading (line 21)
- args in ProxyCurrencyTooltipView._onLoading (line 21)
- kwargs in ProxyCurrencyTooltipView._onLoading (line 21)
- self in ProxyCurrencyTooltipView._onLoading (line 22)
- tx in ProxyCurrencyTooltipView._onLoading (line 23)
- CoinType in ProxyCurrencyTooltipView._onLoading (line 23)
