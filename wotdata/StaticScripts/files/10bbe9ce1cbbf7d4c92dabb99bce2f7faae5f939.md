# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/shop/__init__.py
- Source type: loose
- Package: 
- SHA-1: 89ef8d2e3cb173980856411639f49585859e534e
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- getContextMenuHandlers — function (line 12)
- getViewSettings — function (line 16)
- getBusinessHandlers — function (line 20)
- ShopPackageBusinessHandler — class (line 24)
  - Bases: PackageBusinessHandler
- ShopPackageBusinessHandler.__init__ — method (line 26)
  - Arguments: self
- ShopPackageBusinessHandler.__init__.listeners — assignment (line 27)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> frameworks.wulf (IMPORTS, line 3)
- __init__ -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover (IMPORTS, line 4)
- __init__ -> gui.Scaleform.daapi.view.lobby.shop.vehicle_sell_confirmation_popover (IMPORTS, line 5)
- __init__ -> gui.Scaleform.framework (IMPORTS, line 6)
- __init__ -> gui.Scaleform.framework.package_layout (IMPORTS, line 7)
- __init__ -> gui.Scaleform.genConsts.SHOP_ALIASES (IMPORTS, line 8)
- __init__ -> gui.app_loader (IMPORTS, line 9)
- __init__ -> gui.shared (IMPORTS, line 10)
- __init__.ShopPackageBusinessHandler -> PackageBusinessHandler (INHERITS, line 24)

## Function and method calls

- getViewSettings -> GroupedViewSettings (line 17)
- getViewSettings -> GroupedViewSettings (line 17)
- getBusinessHandlers -> ShopPackageBusinessHandler (line 21)
- ShopPackageBusinessHandler.__init__ -> super().__init__ (line 28)
- ShopPackageBusinessHandler.__init__ -> super (line 28)

## Attribute access

- SHOP_ALIASES.VEHICLE_SELL_CONFIRMATION_POPOVER_ALIAS [LOAD] (line 17)
- WindowLayer.TOP_WINDOW [LOAD] (line 17)
- SHOP_ALIASES.VEHICLE_SELL_CONFIRMATION_POPOVER_ALIAS [LOAD] (line 17)
- SHOP_ALIASES.VEHICLE_SELL_CONFIRMATION_POPOVER_ALIAS [LOAD] (line 17)
- ScopeTemplates.DEFAULT_SCOPE [LOAD] (line 17)
- SHOP_ALIASES.RENTAL_TERM_SELECTION_POPOVER_ALIAS [LOAD] (line 17)
- WindowLayer.TOP_WINDOW [LOAD] (line 17)
- SHOP_ALIASES.RENTAL_TERM_SELECTION_POPOVER_ALIAS [LOAD] (line 17)
- SHOP_ALIASES.RENTAL_TERM_SELECTION_POPOVER_ALIAS [LOAD] (line 17)
- ScopeTemplates.DEFAULT_SCOPE [LOAD] (line 17)
- SHOP_ALIASES.VEHICLE_SELL_CONFIRMATION_POPOVER_ALIAS [LOAD] (line 27)
- self.loadViewByCtxEvent [LOAD] (line 27)
- SHOP_ALIASES.RENTAL_TERM_SELECTION_POPOVER_ALIAS [LOAD] (line 27)
- self.loadViewByCtxEvent [LOAD] (line 27)
- super().__init__ [LOAD] (line 28)
- app_settings.APP_NAME_SPACE.SF_LOBBY [LOAD] (line 28)
- app_settings.APP_NAME_SPACE [LOAD] (line 28)
- EVENT_BUS_SCOPE.LOBBY [LOAD] (line 28)

## Control flow and exception handling

- RETURN in getContextMenuHandlers (line 13)
- RETURN in getViewSettings (line 17)
- RETURN in getBusinessHandlers (line 21)

## Name references

- GroupedViewSettings in getViewSettings (line 17)
- SHOP_ALIASES in getViewSettings (line 17)
- VehicleSellConfirmationPopover in getViewSettings (line 17)
- WindowLayer in getViewSettings (line 17)
- SHOP_ALIASES in getViewSettings (line 17)
- SHOP_ALIASES in getViewSettings (line 17)
- ScopeTemplates in getViewSettings (line 17)
- GroupedViewSettings in getViewSettings (line 17)
- SHOP_ALIASES in getViewSettings (line 17)
- RentalTermSelectionPopover in getViewSettings (line 17)
- WindowLayer in getViewSettings (line 17)
- SHOP_ALIASES in getViewSettings (line 17)
- SHOP_ALIASES in getViewSettings (line 17)
- ScopeTemplates in getViewSettings (line 17)
- ShopPackageBusinessHandler in getBusinessHandlers (line 21)
- SHOP_ALIASES in ShopPackageBusinessHandler.__init__ (line 27)
- self in ShopPackageBusinessHandler.__init__ (line 27)
- SHOP_ALIASES in ShopPackageBusinessHandler.__init__ (line 27)
- self in ShopPackageBusinessHandler.__init__ (line 27)
- super in ShopPackageBusinessHandler.__init__ (line 28)
- ShopPackageBusinessHandler in ShopPackageBusinessHandler.__init__ (line 28)
- self in ShopPackageBusinessHandler.__init__ (line 28)
- listeners in ShopPackageBusinessHandler.__init__ (line 28)
- app_settings in ShopPackageBusinessHandler.__init__ (line 28)
- EVENT_BUS_SCOPE in ShopPackageBusinessHandler.__init__ (line 28)
