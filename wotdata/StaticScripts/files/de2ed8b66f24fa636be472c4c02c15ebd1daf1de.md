# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileGlobalMapView.py
- Source type: loose
- Package: 
- SHA-1: aac487b6741022d4f1e208112b6ab1e9efeb9aa2
- Status: **SOURCE_PARSED**
- Module: ClanProfileGlobalMapView

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ClanProfileGlobalMapView — class (line 8)
  - Bases: ClanProfileBaseView
- ClanProfileGlobalMapView.setClanDossier — method (line 10)
  - Arguments: self; clanDossier
  - Decorators: Name(id='adisp_process', ctx=Load())
- ClanProfileGlobalMapView.setClanDossier.clanInfo — assignment (line 14)
- ClanProfileGlobalMapView.setClanDossier.globalMapStats — assignment (line 20)
- ClanProfileGlobalMapView.setClanDossier.linkage — assignment (line 26)
- ClanProfileGlobalMapView.setClanDossier.linkage — assignment (line 28)
- ClanProfileGlobalMapView.showWaiting — method (line 36)
  - Arguments: self
- ClanProfileGlobalMapView.hideWaiting — method (line 39)
  - Arguments: self
- ClanProfileGlobalMapView._onRegisterFlashComponent — method (line 42)
  - Arguments: self; viewPy; alias

## Imports and inheritance

- ClanProfileGlobalMapView -> __future__ (IMPORTS, line 2)
- ClanProfileGlobalMapView -> adisp (IMPORTS, line 3)
- ClanProfileGlobalMapView -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView (IMPORTS, line 4)
- ClanProfileGlobalMapView -> gui.Scaleform.genConsts.CLANS_ALIASES (IMPORTS, line 5)
- ClanProfileGlobalMapView -> gui.clans.data_wrapper.utils (IMPORTS, line 6)
- ClanProfileGlobalMapView.ClanProfileGlobalMapView -> ClanProfileBaseView (INHERITS, line 8)

## Function and method calls

- ClanProfileGlobalMapView.setClanDossier -> super().setClanDossier (line 12)
- ClanProfileGlobalMapView.setClanDossier -> super (line 12)
- ClanProfileGlobalMapView.setClanDossier -> self._showWaiting (line 13)
- ClanProfileGlobalMapView.setClanDossier -> clanDossier.requestClanInfo (line 14)
- ClanProfileGlobalMapView.setClanDossier -> clanInfo.isValid (line 15)
- ClanProfileGlobalMapView.setClanDossier -> self._updateDummy (line 17)
- ClanProfileGlobalMapView.setClanDossier -> self._hideWaiting (line 18)
- ClanProfileGlobalMapView.setClanDossier -> clanDossier.requestGlobalMapStats (line 20)
- ClanProfileGlobalMapView.setClanDossier -> self.isDisposed (line 21)
- ClanProfileGlobalMapView.setClanDossier -> self._updateClanInfo (line 23)
- ClanProfileGlobalMapView.setClanDossier -> isValueAvailable (line 24)
- ClanProfileGlobalMapView.setClanDossier -> globalMapStats.hasGlobalMap (line 25)
- ClanProfileGlobalMapView.setClanDossier -> self.as_setDataS (line 29)
- ClanProfileGlobalMapView.setClanDossier -> self._updateDummy (line 32)
- ClanProfileGlobalMapView.setClanDossier -> self._updateHeaderState (line 33)
- ClanProfileGlobalMapView.setClanDossier -> self._hideWaiting (line 34)
- ClanProfileGlobalMapView.showWaiting -> self._showWaiting (line 37)
- ClanProfileGlobalMapView.hideWaiting -> self._hideWaiting (line 40)
- ClanProfileGlobalMapView._onRegisterFlashComponent -> viewPy.setProxy (line 44)

## Attribute access

- super().setClanDossier [LOAD] (line 12)
- self._showWaiting [LOAD] (line 13)
- clanDossier.requestClanInfo [LOAD] (line 14)
- clanInfo.isValid [LOAD] (line 15)
- self._dummyMustBeShown [STORE] (line 16)
- self._updateDummy [LOAD] (line 17)
- self._hideWaiting [LOAD] (line 18)
- clanDossier.requestGlobalMapStats [LOAD] (line 20)
- self.isDisposed [LOAD] (line 21)
- self._updateClanInfo [LOAD] (line 23)
- globalMapStats.hasGlobalMap [LOAD] (line 24)
- globalMapStats.hasGlobalMap [LOAD] (line 25)
- CLANS_ALIASES.CLAN_PROFILE_GLOBALMAP_INFO_VIEW_LINKAGE [LOAD] (line 26)
- CLANS_ALIASES.CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_LINKAGE [LOAD] (line 28)
- self.as_setDataS [LOAD] (line 29)
- self._dummyMustBeShown [STORE] (line 31)
- self._updateDummy [LOAD] (line 32)
- self._updateHeaderState [LOAD] (line 33)
- self._hideWaiting [LOAD] (line 34)
- self._showWaiting [LOAD] (line 37)
- self._hideWaiting [LOAD] (line 40)
- CLANS_ALIASES.CLAN_PROFILE_GLOBALMAP_INFO_VIEW_ALIAS [LOAD] (line 43)
- viewPy.setProxy [LOAD] (line 44)
- self._clanDossier [LOAD] (line 44)

## Control flow and exception handling

- YIELD in ClanProfileGlobalMapView.setClanDossier (line 14)
- IF in ClanProfileGlobalMapView.setClanDossier (line 15)
- ATTRIBUTE_ASSIGNMENT in ClanProfileGlobalMapView.setClanDossier (line 16)
- RETURN in ClanProfileGlobalMapView.setClanDossier (line 19)
- YIELD in ClanProfileGlobalMapView.setClanDossier (line 20)
- IF in ClanProfileGlobalMapView.setClanDossier (line 21)
- RETURN in ClanProfileGlobalMapView.setClanDossier (line 22)
- IF in ClanProfileGlobalMapView.setClanDossier (line 24)
- IF in ClanProfileGlobalMapView.setClanDossier (line 25)
- ATTRIBUTE_ASSIGNMENT in ClanProfileGlobalMapView.setClanDossier (line 31)
- IF in ClanProfileGlobalMapView._onRegisterFlashComponent (line 43)

## Name references

- super in ClanProfileGlobalMapView.setClanDossier (line 12)
- ClanProfileGlobalMapView in ClanProfileGlobalMapView.setClanDossier (line 12)
- self in ClanProfileGlobalMapView.setClanDossier (line 12)
- clanDossier in ClanProfileGlobalMapView.setClanDossier (line 12)
- self in ClanProfileGlobalMapView.setClanDossier (line 13)
- clanDossier in ClanProfileGlobalMapView.setClanDossier (line 14)
- clanInfo in ClanProfileGlobalMapView.setClanDossier (line 15)
- self in ClanProfileGlobalMapView.setClanDossier (line 16)
- True in ClanProfileGlobalMapView.setClanDossier (line 16)
- self in ClanProfileGlobalMapView.setClanDossier (line 17)
- self in ClanProfileGlobalMapView.setClanDossier (line 18)
- clanDossier in ClanProfileGlobalMapView.setClanDossier (line 20)
- self in ClanProfileGlobalMapView.setClanDossier (line 21)
- self in ClanProfileGlobalMapView.setClanDossier (line 23)
- clanInfo in ClanProfileGlobalMapView.setClanDossier (line 23)
- isValueAvailable in ClanProfileGlobalMapView.setClanDossier (line 24)
- globalMapStats in ClanProfileGlobalMapView.setClanDossier (line 24)
- globalMapStats in ClanProfileGlobalMapView.setClanDossier (line 25)
- CLANS_ALIASES in ClanProfileGlobalMapView.setClanDossier (line 26)
- CLANS_ALIASES in ClanProfileGlobalMapView.setClanDossier (line 28)
- self in ClanProfileGlobalMapView.setClanDossier (line 29)
- linkage in ClanProfileGlobalMapView.setClanDossier (line 29)
- self in ClanProfileGlobalMapView.setClanDossier (line 31)
- True in ClanProfileGlobalMapView.setClanDossier (line 31)
- self in ClanProfileGlobalMapView.setClanDossier (line 32)
- self in ClanProfileGlobalMapView.setClanDossier (line 33)
- self in ClanProfileGlobalMapView.setClanDossier (line 34)
- self in ClanProfileGlobalMapView.showWaiting (line 37)
- self in ClanProfileGlobalMapView.hideWaiting (line 40)
- alias in ClanProfileGlobalMapView._onRegisterFlashComponent (line 43)
- CLANS_ALIASES in ClanProfileGlobalMapView._onRegisterFlashComponent (line 43)
- viewPy in ClanProfileGlobalMapView._onRegisterFlashComponent (line 44)
- self in ClanProfileGlobalMapView._onRegisterFlashComponent (line 44)
- self in ClanProfileGlobalMapView._onRegisterFlashComponent (line 44)
