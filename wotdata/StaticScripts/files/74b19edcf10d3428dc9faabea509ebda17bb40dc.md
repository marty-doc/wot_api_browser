# Static script analysis

- Source: scripts/client/gui/game_control/browser_filters.pyc
- Source type: loose
- Package: 
- SHA-1: 6bd1f1c3e85af24315d131785e1dc97a46c6f503
- Status: **BYTECODE_DECOMPILED**
- Module: browser_filters

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- getFilters — function (line 12)
- BrowserFilterResult — assignment (line 19)
- _onShowInExternalBrowser — function (line 22)
  - Arguments: url; tags
- _onGoToHangar — function (line 30)
  - Arguments: url; tags
- _onGoToMissions — function (line 39)
  - Arguments: url; tags
- _onGoToPersonalMissions — function (line 47)
  - Arguments: url; tags

## Imports and inheritance

- browser_filters -> __future__ (IMPORTS, line 2)
- browser_filters -> collections (IMPORTS, line 3)
- browser_filters -> debug_utils (IMPORTS, line 4)
- browser_filters -> gui.Scaleform.daapi.settings.views (IMPORTS, line 5)
- browser_filters -> gui.Scaleform.framework.managers.loaders (IMPORTS, line 6)
- browser_filters -> gui.shared (IMPORTS, line 7)
- browser_filters -> gui.shared.event_bus (IMPORTS, line 8)
- browser_filters -> gui.shared.event_dispatcher (IMPORTS, line 9)
- browser_filters -> gui.shared.events (IMPORTS, line 10)
- browser_filters -> gui.shared.event_dispatcher (IMPORTS, line 33)

## Function and method calls

- browser_filters -> namedtuple (line 19)
- _onShowInExternalBrowser -> LOG_DEBUG (line 24)
- _onShowInExternalBrowser -> g_eventBus.handleEvent (line 25)
- _onShowInExternalBrowser -> OpenLinkEvent (line 25)
- _onShowInExternalBrowser -> BrowserFilterResult (line 26)
- _onShowInExternalBrowser -> BrowserFilterResult (line 27)
- _onGoToHangar -> LOG_DEBUG (line 32)
- _onGoToHangar -> showHangar (line 34)
- _onGoToHangar -> BrowserFilterResult (line 35)
- _onGoToHangar -> BrowserFilterResult (line 36)
- _onGoToMissions -> LOG_DEBUG (line 41)
- _onGoToMissions -> g_eventBus.handleEvent (line 42)
- _onGoToMissions -> LoadViewEvent (line 42)
- _onGoToMissions -> SFViewLoadParams (line 42)
- _onGoToMissions -> BrowserFilterResult (line 43)
- _onGoToMissions -> BrowserFilterResult (line 44)
- _onGoToPersonalMissions -> LOG_DEBUG (line 49)
- _onGoToPersonalMissions -> showPersonalMissionCampaignSelectorWindow (line 50)
- _onGoToPersonalMissions -> BrowserFilterResult (line 51)
- _onGoToPersonalMissions -> BrowserFilterResult (line 52)

## Attribute access

- BrowserFilterResult.__new__.__defaults__ [STORE] (line 20)
- BrowserFilterResult.__new__ [LOAD] (line 20)
- g_eventBus.handleEvent [LOAD] (line 25)
- OpenLinkEvent.SPECIFIED [LOAD] (line 25)
- g_eventBus.handleEvent [LOAD] (line 42)
- VIEW_ALIAS.LOBBY_MISSIONS [LOAD] (line 42)
- EVENT_BUS_SCOPE.LOBBY [LOAD] (line 42)

## Control flow and exception handling

- RETURN in getFilters (line 13)
- ATTRIBUTE_ASSIGNMENT in browser_filters (line 20)
- IF in _onShowInExternalBrowser (line 23)
- RETURN in _onShowInExternalBrowser (line 26)
- RETURN in _onShowInExternalBrowser (line 27)
- IF in _onGoToHangar (line 31)
- RETURN in _onGoToHangar (line 35)
- RETURN in _onGoToHangar (line 36)
- IF in _onGoToMissions (line 40)
- RETURN in _onGoToMissions (line 43)
- RETURN in _onGoToMissions (line 44)
- IF in _onGoToPersonalMissions (line 48)
- RETURN in _onGoToPersonalMissions (line 51)
- RETURN in _onGoToPersonalMissions (line 52)

## Name references

- _onShowInExternalBrowser in getFilters (line 13)
- _onGoToHangar in getFilters (line 14)
- _onGoToMissions in getFilters (line 15)
- _onGoToPersonalMissions in getFilters (line 16)
- namedtuple in browser_filters (line 19)
- BrowserFilterResult in browser_filters (line 20)
- False in browser_filters (line 20)
- False in browser_filters (line 20)
- tags in _onShowInExternalBrowser (line 23)
- LOG_DEBUG in _onShowInExternalBrowser (line 24)
- url in _onShowInExternalBrowser (line 24)
- g_eventBus in _onShowInExternalBrowser (line 25)
- OpenLinkEvent in _onShowInExternalBrowser (line 25)
- OpenLinkEvent in _onShowInExternalBrowser (line 25)
- url in _onShowInExternalBrowser (line 25)
- BrowserFilterResult in _onShowInExternalBrowser (line 26)
- True in _onShowInExternalBrowser (line 26)
- BrowserFilterResult in _onShowInExternalBrowser (line 27)
- tags in _onGoToHangar (line 31)
- LOG_DEBUG in _onGoToHangar (line 32)
- url in _onGoToHangar (line 32)
- showHangar in _onGoToHangar (line 34)
- BrowserFilterResult in _onGoToHangar (line 35)
- True in _onGoToHangar (line 35)
- BrowserFilterResult in _onGoToHangar (line 36)
- tags in _onGoToMissions (line 40)
- LOG_DEBUG in _onGoToMissions (line 41)
- url in _onGoToMissions (line 41)
- g_eventBus in _onGoToMissions (line 42)
- LoadViewEvent in _onGoToMissions (line 42)
- SFViewLoadParams in _onGoToMissions (line 42)
- VIEW_ALIAS in _onGoToMissions (line 42)
- EVENT_BUS_SCOPE in _onGoToMissions (line 42)
- BrowserFilterResult in _onGoToMissions (line 43)
- True in _onGoToMissions (line 43)
- True in _onGoToMissions (line 43)
- BrowserFilterResult in _onGoToMissions (line 44)
- tags in _onGoToPersonalMissions (line 48)
- LOG_DEBUG in _onGoToPersonalMissions (line 49)
- url in _onGoToPersonalMissions (line 49)
- showPersonalMissionCampaignSelectorWindow in _onGoToPersonalMissions (line 50)
- BrowserFilterResult in _onGoToPersonalMissions (line 51)
- True in _onGoToPersonalMissions (line 51)
- True in _onGoToPersonalMissions (line 51)
- BrowserFilterResult in _onGoToPersonalMissions (line 52)
