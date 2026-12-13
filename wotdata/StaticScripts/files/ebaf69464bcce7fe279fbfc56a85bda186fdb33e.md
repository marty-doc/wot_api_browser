# Static script analysis

- Source: scripts/client/gui/impl/lobby/platoon/tooltip/platoon_wtr_tooltip.py
- Source type: loose
- Package: 
- SHA-1: 16b1184a137f5ef241e738a15d077c7317a81061
- Status: **SOURCE_PARSED**
- Module: platoon_wtr_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- WTRTooltip — class (line 7)
  - Bases: ViewImpl
- WTRTooltip.__init__ — method (line 9)
  - Arguments: self; name; clanTag; badgeID; rating
- WTRTooltip.__init__.settings — assignment (line 14)
- WTRTooltip.viewModel — property (line 17)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- WTRTooltip._onLoading — method (line 21)
  - Arguments: self

## Imports and inheritance

- platoon_wtr_tooltip -> gui.impl.gen (IMPORTS, line 2)
- platoon_wtr_tooltip -> frameworks.wulf (IMPORTS, line 3)
- platoon_wtr_tooltip -> gui.impl.gen.view_models.views.lobby.platoon.common_player_data_model (IMPORTS, line 4)
- platoon_wtr_tooltip -> gui.impl.pub (IMPORTS, line 5)
- platoon_wtr_tooltip.WTRTooltip -> ViewImpl (INHERITS, line 7)

## Function and method calls

- WTRTooltip.__init__ -> ViewSettings (line 14)
- WTRTooltip.__init__ -> R.views.lobby.platoon.WTRTooltip (line 14)
- WTRTooltip.__init__ -> CommonPlayerDataModel (line 14)
- WTRTooltip.__init__ -> super().__init__ (line 15)
- WTRTooltip.__init__ -> super (line 15)
- WTRTooltip.viewModel -> self.getViewModel (line 19)
- WTRTooltip._onLoading -> self.viewModel.transaction (line 22)
- WTRTooltip._onLoading -> model.setName (line 23)
- WTRTooltip._onLoading -> model.setClanTag (line 24)
- WTRTooltip._onLoading -> model.setBadgeID (line 25)
- WTRTooltip._onLoading -> model.setRating (line 26)

## Attribute access

- self.__name [STORE] (line 10)
- self.__clanTag [STORE] (line 11)
- self.__badgeID [STORE] (line 12)
- self.__rating [STORE] (line 13)
- R.views.lobby.platoon.WTRTooltip [LOAD] (line 14)
- R.views.lobby.platoon [LOAD] (line 14)
- R.views.lobby [LOAD] (line 14)
- R.views [LOAD] (line 14)
- super().__init__ [LOAD] (line 15)
- self.getViewModel [LOAD] (line 19)
- self.viewModel.transaction [LOAD] (line 22)
- self.viewModel [LOAD] (line 22)
- model.setName [LOAD] (line 23)
- self.__name [LOAD] (line 23)
- model.setClanTag [LOAD] (line 24)
- self.__clanTag [LOAD] (line 24)
- model.setBadgeID [LOAD] (line 25)
- self.__badgeID [LOAD] (line 25)
- model.setRating [LOAD] (line 26)
- self.__rating [LOAD] (line 26)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in WTRTooltip.__init__ (line 10)
- ATTRIBUTE_ASSIGNMENT in WTRTooltip.__init__ (line 11)
- ATTRIBUTE_ASSIGNMENT in WTRTooltip.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in WTRTooltip.__init__ (line 13)
- RETURN in WTRTooltip.viewModel (line 19)
- WITH in WTRTooltip._onLoading (line 22)

## Name references

- self in WTRTooltip.__init__ (line 10)
- name in WTRTooltip.__init__ (line 10)
- self in WTRTooltip.__init__ (line 11)
- clanTag in WTRTooltip.__init__ (line 11)
- self in WTRTooltip.__init__ (line 12)
- badgeID in WTRTooltip.__init__ (line 12)
- self in WTRTooltip.__init__ (line 13)
- rating in WTRTooltip.__init__ (line 13)
- ViewSettings in WTRTooltip.__init__ (line 14)
- R in WTRTooltip.__init__ (line 14)
- CommonPlayerDataModel in WTRTooltip.__init__ (line 14)
- super in WTRTooltip.__init__ (line 15)
- WTRTooltip in WTRTooltip.__init__ (line 15)
- self in WTRTooltip.__init__ (line 15)
- settings in WTRTooltip.__init__ (line 15)
- self in WTRTooltip.viewModel (line 19)
- self in WTRTooltip._onLoading (line 22)
- model in WTRTooltip._onLoading (line 23)
- self in WTRTooltip._onLoading (line 23)
- model in WTRTooltip._onLoading (line 24)
- self in WTRTooltip._onLoading (line 24)
- model in WTRTooltip._onLoading (line 25)
- self in WTRTooltip._onLoading (line 25)
- model in WTRTooltip._onLoading (line 26)
- self in WTRTooltip._onLoading (line 26)
