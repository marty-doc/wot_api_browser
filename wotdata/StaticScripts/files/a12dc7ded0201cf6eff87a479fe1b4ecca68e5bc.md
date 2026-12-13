# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileGlobalMapInfoView.py
- Source type: loose
- Package: 
- SHA-1: f69cc6cc50840eea4af51bc1253d3aa24effd8f6
- Status: **SOURCE_PARSED**
- Module: ClanProfileGlobalMapInfoView

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ClanProfileGlobalMapInfoView — class (line 15)
  - Bases: ClanProfileGlobalMapInfoViewMeta
- ClanProfileGlobalMapInfoView.__init__ — method (line 17)
  - Arguments: self
- ClanProfileGlobalMapInfoView.setProxy — method (line 23)
  - Arguments: self; proxy; clanDossier
  - Decorators: Name(id='adisp_process', ctx=Load())
- ClanProfileGlobalMapInfoView.setProxy.globalMapStats — assignment (line 28)
- ClanProfileGlobalMapInfoView.setProxy.ratings — assignment (line 29)
- ClanProfileGlobalMapInfoView.setProxy.favouriteAttrs — assignment (line 30)
- ClanProfileGlobalMapInfoView.setProxy.primeTime — assignment (line 33)
- ClanProfileGlobalMapInfoView.setProxy.primeTime — assignment (line 34)
- ClanProfileGlobalMapInfoView.setProxy.data — assignment (line 35)
- ClanProfileGlobalMapInfoView._dispose — method (line 42)
  - Arguments: self
- ClanProfileGlobalMapInfoView._onRegisterFlashComponent — method (line 48)
  - Arguments: self; viewPy; alias

## Imports and inheritance

- ClanProfileGlobalMapInfoView -> __future__ (IMPORTS, line 2)
- ClanProfileGlobalMapInfoView -> weakref (IMPORTS, line 3)
- ClanProfileGlobalMapInfoView -> adisp (IMPORTS, line 4)
- ClanProfileGlobalMapInfoView -> gui.Scaleform.daapi.view.lobby.clans.profile.clan_statistics_vos (IMPORTS, line 5)
- ClanProfileGlobalMapInfoView -> gui.Scaleform.daapi.view.meta.ClanProfileGlobalMapInfoViewMeta (IMPORTS, line 6)
- ClanProfileGlobalMapInfoView -> gui.Scaleform.genConsts.CLANS_ALIASES (IMPORTS, line 7)
- ClanProfileGlobalMapInfoView -> gui.Scaleform.locale.CLANS (IMPORTS, line 8)
- ClanProfileGlobalMapInfoView -> gui.clans.data_wrapper.utils (IMPORTS, line 9)
- ClanProfileGlobalMapInfoView -> gui.impl (IMPORTS, line 10)
- ClanProfileGlobalMapInfoView -> gui.shared.formatters (IMPORTS, line 11)
- ClanProfileGlobalMapInfoView -> helpers (IMPORTS, line 12)
- ClanProfileGlobalMapInfoView -> helpers.i18n (IMPORTS, line 13)
- ClanProfileGlobalMapInfoView.ClanProfileGlobalMapInfoView -> ClanProfileGlobalMapInfoViewMeta (INHERITS, line 15)

## Function and method calls

- ClanProfileGlobalMapInfoView.__init__ -> super().__init__ (line 18)
- ClanProfileGlobalMapInfoView.__init__ -> super (line 18)
- ClanProfileGlobalMapInfoView.setProxy -> weakref.proxy (line 25)
- ClanProfileGlobalMapInfoView.setProxy -> proxy.showWaiting (line 27)
- ClanProfileGlobalMapInfoView.setProxy -> clanDossier.requestGlobalMapStats (line 28)
- ClanProfileGlobalMapInfoView.setProxy -> clanDossier.requestClanRatings (line 29)
- ClanProfileGlobalMapInfoView.setProxy -> clanDossier.requestFavouriteAttributes (line 30)
- ClanProfileGlobalMapInfoView.setProxy -> self.isDisposed (line 31)
- ClanProfileGlobalMapInfoView.setProxy -> formatField (line 33)
- ClanProfileGlobalMapInfoView.setProxy -> backport.getShortTimeFormat (line 33)
- ClanProfileGlobalMapInfoView.setProxy -> text_styles.standard (line 34)
- ClanProfileGlobalMapInfoView.setProxy -> _ms (line 34)
- ClanProfileGlobalMapInfoView.setProxy -> text_styles.main (line 34)
- ClanProfileGlobalMapInfoView.setProxy -> FortGlobalMapStatistics (line 35)
- ClanProfileGlobalMapInfoView.setProxy -> self.as_setDataS (line 39)
- ClanProfileGlobalMapInfoView.setProxy -> proxy.hideWaiting (line 40)
- ClanProfileGlobalMapInfoView._dispose -> super()._dispose (line 45)
- ClanProfileGlobalMapInfoView._dispose -> super (line 45)
- ClanProfileGlobalMapInfoView._onRegisterFlashComponent -> viewPy.setProxy (line 50)

## Attribute access

- super().__init__ [LOAD] (line 18)
- self._clanDossier [STORE] (line 19)
- self._proxy [STORE] (line 20)
- self._proxy [STORE] (line 25)
- weakref.proxy [LOAD] (line 25)
- self._clanDossier [STORE] (line 26)
- proxy.showWaiting [LOAD] (line 27)
- clanDossier.requestGlobalMapStats [LOAD] (line 28)
- clanDossier.requestClanRatings [LOAD] (line 29)
- clanDossier.requestFavouriteAttributes [LOAD] (line 30)
- self.isDisposed [LOAD] (line 31)
- favouriteAttrs.getFavoritePrimetime [LOAD] (line 33)
- backport.getShortTimeFormat [LOAD] (line 33)
- x.hour [LOAD] (line 33)
- time_utils.ONE_HOUR [LOAD] (line 33)
- x.minute [LOAD] (line 33)
- time_utils.ONE_MINUTE [LOAD] (line 33)
- text_styles.standard [LOAD] (line 34)
- CLANS.GLOBALMAPVIEW_POPULARPRIMETIME [LOAD] (line 34)
- text_styles.main [LOAD] (line 34)
- self.as_setDataS [LOAD] (line 39)
- proxy.hideWaiting [LOAD] (line 40)
- self._proxy [STORE] (line 43)
- self._clanDossier [STORE] (line 44)
- super()._dispose [LOAD] (line 45)
- CLANS_ALIASES.CLAN_PROFILE_TABLE_STATISTICS_VIEW_ALIAS [LOAD] (line 49)
- viewPy.setProxy [LOAD] (line 50)
- self._proxy [LOAD] (line 50)
- self._clanDossier [LOAD] (line 50)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ClanProfileGlobalMapInfoView.__init__ (line 19)
- ATTRIBUTE_ASSIGNMENT in ClanProfileGlobalMapInfoView.__init__ (line 20)
- RETURN in ClanProfileGlobalMapInfoView.__init__ (line 21)
- ATTRIBUTE_ASSIGNMENT in ClanProfileGlobalMapInfoView.setProxy (line 25)
- ATTRIBUTE_ASSIGNMENT in ClanProfileGlobalMapInfoView.setProxy (line 26)
- YIELD in ClanProfileGlobalMapInfoView.setProxy (line 28)
- YIELD in ClanProfileGlobalMapInfoView.setProxy (line 29)
- YIELD in ClanProfileGlobalMapInfoView.setProxy (line 30)
- IF in ClanProfileGlobalMapInfoView.setProxy (line 31)
- RETURN in ClanProfileGlobalMapInfoView.setProxy (line 32)
- ATTRIBUTE_ASSIGNMENT in ClanProfileGlobalMapInfoView._dispose (line 43)
- ATTRIBUTE_ASSIGNMENT in ClanProfileGlobalMapInfoView._dispose (line 44)
- RETURN in ClanProfileGlobalMapInfoView._dispose (line 46)
- IF in ClanProfileGlobalMapInfoView._onRegisterFlashComponent (line 49)

## Name references

- super in ClanProfileGlobalMapInfoView.__init__ (line 18)
- ClanProfileGlobalMapInfoView in ClanProfileGlobalMapInfoView.__init__ (line 18)
- self in ClanProfileGlobalMapInfoView.__init__ (line 18)
- self in ClanProfileGlobalMapInfoView.__init__ (line 19)
- None in ClanProfileGlobalMapInfoView.__init__ (line 19)
- self in ClanProfileGlobalMapInfoView.__init__ (line 20)
- None in ClanProfileGlobalMapInfoView.__init__ (line 20)
- self in ClanProfileGlobalMapInfoView.setProxy (line 25)
- weakref in ClanProfileGlobalMapInfoView.setProxy (line 25)
- proxy in ClanProfileGlobalMapInfoView.setProxy (line 25)
- self in ClanProfileGlobalMapInfoView.setProxy (line 26)
- clanDossier in ClanProfileGlobalMapInfoView.setProxy (line 26)
- proxy in ClanProfileGlobalMapInfoView.setProxy (line 27)
- clanDossier in ClanProfileGlobalMapInfoView.setProxy (line 28)
- clanDossier in ClanProfileGlobalMapInfoView.setProxy (line 29)
- clanDossier in ClanProfileGlobalMapInfoView.setProxy (line 30)
- self in ClanProfileGlobalMapInfoView.setProxy (line 31)
- formatField in ClanProfileGlobalMapInfoView.setProxy (line 33)
- favouriteAttrs in ClanProfileGlobalMapInfoView.setProxy (line 33)
- backport in ClanProfileGlobalMapInfoView.setProxy (line 33)
- x in ClanProfileGlobalMapInfoView.setProxy (line 33)
- time_utils in ClanProfileGlobalMapInfoView.setProxy (line 33)
- x in ClanProfileGlobalMapInfoView.setProxy (line 33)
- time_utils in ClanProfileGlobalMapInfoView.setProxy (line 33)
- text_styles in ClanProfileGlobalMapInfoView.setProxy (line 34)
- _ms in ClanProfileGlobalMapInfoView.setProxy (line 34)
- CLANS in ClanProfileGlobalMapInfoView.setProxy (line 34)
- text_styles in ClanProfileGlobalMapInfoView.setProxy (line 34)
- primeTime in ClanProfileGlobalMapInfoView.setProxy (line 34)
- FortGlobalMapStatistics in ClanProfileGlobalMapInfoView.setProxy (line 35)
- globalMapStats in ClanProfileGlobalMapInfoView.setProxy (line 35)
- ratings in ClanProfileGlobalMapInfoView.setProxy (line 36)
- favouriteAttrs in ClanProfileGlobalMapInfoView.setProxy (line 37)
- data in ClanProfileGlobalMapInfoView.setProxy (line 38)
- primeTime in ClanProfileGlobalMapInfoView.setProxy (line 38)
- self in ClanProfileGlobalMapInfoView.setProxy (line 39)
- data in ClanProfileGlobalMapInfoView.setProxy (line 39)
- proxy in ClanProfileGlobalMapInfoView.setProxy (line 40)
- self in ClanProfileGlobalMapInfoView._dispose (line 43)
- None in ClanProfileGlobalMapInfoView._dispose (line 43)
- self in ClanProfileGlobalMapInfoView._dispose (line 44)
- None in ClanProfileGlobalMapInfoView._dispose (line 44)
- super in ClanProfileGlobalMapInfoView._dispose (line 45)
- ClanProfileGlobalMapInfoView in ClanProfileGlobalMapInfoView._dispose (line 45)
- self in ClanProfileGlobalMapInfoView._dispose (line 45)
- alias in ClanProfileGlobalMapInfoView._onRegisterFlashComponent (line 49)
- CLANS_ALIASES in ClanProfileGlobalMapInfoView._onRegisterFlashComponent (line 49)
- viewPy in ClanProfileGlobalMapInfoView._onRegisterFlashComponent (line 50)
- self in ClanProfileGlobalMapInfoView._onRegisterFlashComponent (line 50)
- self in ClanProfileGlobalMapInfoView._onRegisterFlashComponent (line 50)
