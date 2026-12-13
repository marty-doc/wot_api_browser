# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_marketplace_token_tooltip.py
- Source type: loose
- Package: 
- SHA-1: 6de821f3b60f21db556991066f4412a018f4b0ff
- Status: **SOURCE_PARSED**
- Module: ny_marketplace_token_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- NyMarketplaceTokenTooltip — class (line 7)
  - Bases: ViewImpl
- NyMarketplaceTokenTooltip.__slots__ — assignment (line 8)
- NyMarketplaceTokenTooltip.__init__ — method (line 10)
  - Arguments: self
- NyMarketplaceTokenTooltip.__init__.settings — assignment (line 11)

## Imports and inheritance

- ny_marketplace_token_tooltip -> __future__ (IMPORTS, line 2)
- ny_marketplace_token_tooltip -> frameworks.wulf (IMPORTS, line 3)
- ny_marketplace_token_tooltip -> gui.impl.gen (IMPORTS, line 4)
- ny_marketplace_token_tooltip -> gui.impl.pub (IMPORTS, line 5)
- ny_marketplace_token_tooltip.NyMarketplaceTokenTooltip -> ViewImpl (INHERITS, line 7)

## Function and method calls

- NyMarketplaceTokenTooltip.__init__ -> ViewSettings (line 11)
- NyMarketplaceTokenTooltip.__init__ -> R.views.holiday_ops.mono.holiday_ops.tooltips.ho_marketplace_token_tooltip (line 11)
- NyMarketplaceTokenTooltip.__init__ -> ViewModel (line 12)
- NyMarketplaceTokenTooltip.__init__ -> super().__init__ (line 13)
- NyMarketplaceTokenTooltip.__init__ -> super (line 13)

## Attribute access

- R.views.holiday_ops.mono.holiday_ops.tooltips.ho_marketplace_token_tooltip [LOAD] (line 11)
- R.views.holiday_ops.mono.holiday_ops.tooltips [LOAD] (line 11)
- R.views.holiday_ops.mono.holiday_ops [LOAD] (line 11)
- R.views.holiday_ops.mono [LOAD] (line 11)
- R.views.holiday_ops [LOAD] (line 11)
- R.views [LOAD] (line 11)
- settings.model [STORE] (line 12)
- super().__init__ [LOAD] (line 13)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in NyMarketplaceTokenTooltip.__init__ (line 12)

## Name references

- ViewSettings in NyMarketplaceTokenTooltip.__init__ (line 11)
- R in NyMarketplaceTokenTooltip.__init__ (line 11)
- settings in NyMarketplaceTokenTooltip.__init__ (line 12)
- ViewModel in NyMarketplaceTokenTooltip.__init__ (line 12)
- super in NyMarketplaceTokenTooltip.__init__ (line 13)
- NyMarketplaceTokenTooltip in NyMarketplaceTokenTooltip.__init__ (line 13)
- self in NyMarketplaceTokenTooltip.__init__ (line 13)
- settings in NyMarketplaceTokenTooltip.__init__ (line 13)
