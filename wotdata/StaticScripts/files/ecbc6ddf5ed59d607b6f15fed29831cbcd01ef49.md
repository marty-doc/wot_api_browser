# Static script analysis

- Source: scripts/client/gui/impl/lobby/easy_tank_equip/dialogs/contents/easy_tank_equip_exchange_content.py
- Source type: loose
- Package: 
- SHA-1: 8e0ef0a0bc35afe524f36b36aaac7686bd9d1fc5
- Status: **SOURCE_PARSED**
- Module: easy_tank_equip_exchange_content

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EasyTankEquipExchangeContent — class (line 10)
  - Bases: ExchangeContent
- EasyTankEquipExchangeContent.__init__ — method (line 12)
  - Arguments: self; fromItem; toItem; viewModel; needItem; availableGoldAmount
  - Defaults: Name(id='None', ctx=Load()); Num(n=0); Num(n=0)
- EasyTankEquipExchangeContent._getAvailableGoldAmount — method (line 16)
  - Arguments: self
- EasyTankEquipExchangeContent._getAvailableGoldAmount.availableGoldAmount — assignment (line 17)

## Imports and inheritance

- easy_tank_equip_exchange_content -> typing (IMPORTS, line 2)
- easy_tank_equip_exchange_content -> gui.impl.gen.view_models.views.lobby.exchange.currency_model (IMPORTS, line 3)
- easy_tank_equip_exchange_content -> gui.impl.lobby.dialogs.contents.exchange_content (IMPORTS, line 4)
- easy_tank_equip_exchange_content -> gui.impl.lobby.exchange.currency_tab_view (IMPORTS, line 5)
- easy_tank_equip_exchange_content -> gui.impl.gen.view_models.common.exchange_panel_model (IMPORTS, line 7)
- easy_tank_equip_exchange_content -> gui.impl.lobby.dialogs.contents.exchange_content (IMPORTS, line 8)
- easy_tank_equip_exchange_content.EasyTankEquipExchangeContent -> ExchangeContent (INHERITS, line 10)

## Function and method calls

- EasyTankEquipExchangeContent.__init__ -> super().__init__ (line 13)
- EasyTankEquipExchangeContent.__init__ -> super (line 13)
- EasyTankEquipExchangeContent._getAvailableGoldAmount -> getCurrencyValueFromType (line 17)

## Attribute access

- super().__init__ [LOAD] (line 13)
- self.__availableGoldAmount [STORE] (line 14)
- self.__availableGoldAmount [LOAD] (line 17)
- CurrencyType.GOLD [LOAD] (line 17)
- self.__availableGoldAmount [LOAD] (line 17)

## Control flow and exception handling

- IF in easy_tank_equip_exchange_content (line 6)
- ATTRIBUTE_ASSIGNMENT in EasyTankEquipExchangeContent.__init__ (line 14)
- RETURN in EasyTankEquipExchangeContent._getAvailableGoldAmount (line 18)

## Name references

- TYPE_CHECKING in easy_tank_equip_exchange_content (line 6)
- super in EasyTankEquipExchangeContent.__init__ (line 13)
- EasyTankEquipExchangeContent in EasyTankEquipExchangeContent.__init__ (line 13)
- self in EasyTankEquipExchangeContent.__init__ (line 13)
- fromItem in EasyTankEquipExchangeContent.__init__ (line 13)
- toItem in EasyTankEquipExchangeContent.__init__ (line 13)
- viewModel in EasyTankEquipExchangeContent.__init__ (line 13)
- needItem in EasyTankEquipExchangeContent.__init__ (line 13)
- self in EasyTankEquipExchangeContent.__init__ (line 14)
- availableGoldAmount in EasyTankEquipExchangeContent.__init__ (line 14)
- self in EasyTankEquipExchangeContent._getAvailableGoldAmount (line 17)
- getCurrencyValueFromType in EasyTankEquipExchangeContent._getAvailableGoldAmount (line 17)
- CurrencyType in EasyTankEquipExchangeContent._getAvailableGoldAmount (line 17)
- self in EasyTankEquipExchangeContent._getAvailableGoldAmount (line 17)
- availableGoldAmount in EasyTankEquipExchangeContent._getAvailableGoldAmount (line 18)
