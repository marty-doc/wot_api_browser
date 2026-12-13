# Static script analysis

- Source: scripts/client/gui/wgcg/elen/handlers.py
- Source type: loose
- Package: 
- SHA-1: 2772c96b6b3d0bdc4b05bf96ed9cb1cfec0c1c84
- Status: **SOURCE_PARSED**
- Module: handlers

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ElenRequestHandlers — class (line 5)
  - Bases: RequestHandlers
- ElenRequestHandlers.get — method (line 7)
  - Arguments: self
- ElenRequestHandlers.get.handlers — assignment (line 8)
- ElenRequestHandlers.__getEventsData — method (line 19)
  - Arguments: self; ctx; callback
- ElenRequestHandlers.__getPlayerData — method (line 22)
  - Arguments: self; ctx; callback
- ElenRequestHandlers.__joinEvent — method (line 25)
  - Arguments: self; ctx; callback
- ElenRequestHandlers.__leaveEvent — method (line 28)
  - Arguments: self; ctx; callback
- ElenRequestHandlers.__getMyEventTop — method (line 31)
  - Arguments: self; ctx; callback
- ElenRequestHandlers.__getMyLeaderboardPosition — method (line 34)
  - Arguments: self; ctx; callback
- ElenRequestHandlers.__getLeaderboard — method (line 37)
  - Arguments: self; ctx; callback
- ElenRequestHandlers.__getHangarFlag — method (line 40)
  - Arguments: self; ctx; callback
- ElenRequestHandlers.__getPlayerProgression — method (line 43)
  - Arguments: self; ctx; callback

## Imports and inheritance

- handlers -> gui.wgcg.base.handlers (IMPORTS, line 2)
- handlers -> gui.wgcg.settings (IMPORTS, line 3)
- handlers.ElenRequestHandlers -> RequestHandlers (INHERITS, line 5)

## Function and method calls

- ElenRequestHandlers.__getEventsData -> self._requester.doRequestEx (line 20)
- ElenRequestHandlers.__getPlayerData -> self._requester.doRequestEx (line 23)
- ElenRequestHandlers.__joinEvent -> self._requester.doRequestEx (line 26)
- ElenRequestHandlers.__joinEvent -> ctx.getEventID (line 26)
- ElenRequestHandlers.__leaveEvent -> self._requester.doRequestEx (line 29)
- ElenRequestHandlers.__leaveEvent -> ctx.getEventID (line 29)
- ElenRequestHandlers.__getMyEventTop -> self._requester.doRequestEx (line 32)
- ElenRequestHandlers.__getMyEventTop -> ctx.getEventID (line 32)
- ElenRequestHandlers.__getMyLeaderboardPosition -> self._requester.doRequestEx (line 35)
- ElenRequestHandlers.__getMyLeaderboardPosition -> ctx.getEventID (line 35)
- ElenRequestHandlers.__getMyLeaderboardPosition -> ctx.getLeaderboardID (line 35)
- ElenRequestHandlers.__getLeaderboard -> self._requester.doRequestEx (line 38)
- ElenRequestHandlers.__getLeaderboard -> ctx.getEventID (line 38)
- ElenRequestHandlers.__getLeaderboard -> ctx.getPageNumber (line 38)
- ElenRequestHandlers.__getLeaderboard -> ctx.getLeaderboardID (line 38)
- ElenRequestHandlers.__getHangarFlag -> self._requester.doRequestEx (line 41)
- ElenRequestHandlers.__getPlayerProgression -> self._requester.doRequestEx (line 44)
- ElenRequestHandlers.__getPlayerProgression -> ctx.getEventID (line 44)
- ElenRequestHandlers.__getPlayerProgression -> ctx.getLeaderboardID (line 44)

## Attribute access

- WebRequestDataType.EVENT_BOARDS_GET_EVENTS_DATA [LOAD] (line 8)
- WebRequestDataType.EVENT_BOARDS_GET_PLAYER_DATA [LOAD] (line 9)
- WebRequestDataType.EVENT_BOARDS_JOIN_EVENT [LOAD] (line 10)
- WebRequestDataType.EVENT_BOARDS_LEAVE_EVENT [LOAD] (line 11)
- WebRequestDataType.EVENT_BOARDS_GET_MY_EVENT_TOP [LOAD] (line 12)
- WebRequestDataType.EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION [LOAD] (line 13)
- WebRequestDataType.EVENT_BOARDS_GET_LEADERBOARD [LOAD] (line 14)
- WebRequestDataType.EVENT_BOARDS_GET_HANGAR_FLAG [LOAD] (line 15)
- WebRequestDataType.EVENT_BOARDS_GET_PLAYER_PROGRESSION [LOAD] (line 16)
- self.__getEventsData [LOAD] (line 8)
- self.__getPlayerData [LOAD] (line 9)
- self.__joinEvent [LOAD] (line 10)
- self.__leaveEvent [LOAD] (line 11)
- self.__getMyEventTop [LOAD] (line 12)
- self.__getMyLeaderboardPosition [LOAD] (line 13)
- self.__getLeaderboard [LOAD] (line 14)
- self.__getHangarFlag [LOAD] (line 15)
- self.__getPlayerProgression [LOAD] (line 16)
- self._requester.doRequestEx [LOAD] (line 20)
- self._requester [LOAD] (line 20)
- self._requester.doRequestEx [LOAD] (line 23)
- self._requester [LOAD] (line 23)
- self._requester.doRequestEx [LOAD] (line 26)
- self._requester [LOAD] (line 26)
- ctx.getEventID [LOAD] (line 26)
- self._requester.doRequestEx [LOAD] (line 29)
- self._requester [LOAD] (line 29)
- ctx.getEventID [LOAD] (line 29)
- self._requester.doRequestEx [LOAD] (line 32)
- self._requester [LOAD] (line 32)
- ctx.getEventID [LOAD] (line 32)
- self._requester.doRequestEx [LOAD] (line 35)
- self._requester [LOAD] (line 35)
- ctx.getEventID [LOAD] (line 35)
- ctx.getLeaderboardID [LOAD] (line 35)
- self._requester.doRequestEx [LOAD] (line 38)
- self._requester [LOAD] (line 38)
- ctx.getEventID [LOAD] (line 38)
- ctx.getPageNumber [LOAD] (line 38)
- ctx.getLeaderboardID [LOAD] (line 38)
- self._requester.doRequestEx [LOAD] (line 41)
- self._requester [LOAD] (line 41)
- self._requester.doRequestEx [LOAD] (line 44)
- self._requester [LOAD] (line 44)
- ctx.getEventID [LOAD] (line 44)
- ctx.getLeaderboardID [LOAD] (line 44)

## Control flow and exception handling

- RETURN in ElenRequestHandlers.get (line 17)

## Name references

- WebRequestDataType in ElenRequestHandlers.get (line 8)
- WebRequestDataType in ElenRequestHandlers.get (line 9)
- WebRequestDataType in ElenRequestHandlers.get (line 10)
- WebRequestDataType in ElenRequestHandlers.get (line 11)
- WebRequestDataType in ElenRequestHandlers.get (line 12)
- WebRequestDataType in ElenRequestHandlers.get (line 13)
- WebRequestDataType in ElenRequestHandlers.get (line 14)
- WebRequestDataType in ElenRequestHandlers.get (line 15)
- WebRequestDataType in ElenRequestHandlers.get (line 16)
- self in ElenRequestHandlers.get (line 8)
- self in ElenRequestHandlers.get (line 9)
- self in ElenRequestHandlers.get (line 10)
- self in ElenRequestHandlers.get (line 11)
- self in ElenRequestHandlers.get (line 12)
- self in ElenRequestHandlers.get (line 13)
- self in ElenRequestHandlers.get (line 14)
- self in ElenRequestHandlers.get (line 15)
- self in ElenRequestHandlers.get (line 16)
- handlers in ElenRequestHandlers.get (line 17)
- self in ElenRequestHandlers.__getEventsData (line 20)
- ctx in ElenRequestHandlers.__getEventsData (line 20)
- callback in ElenRequestHandlers.__getEventsData (line 20)
- self in ElenRequestHandlers.__getPlayerData (line 23)
- ctx in ElenRequestHandlers.__getPlayerData (line 23)
- callback in ElenRequestHandlers.__getPlayerData (line 23)
- self in ElenRequestHandlers.__joinEvent (line 26)
- ctx in ElenRequestHandlers.__joinEvent (line 26)
- callback in ElenRequestHandlers.__joinEvent (line 26)
- ctx in ElenRequestHandlers.__joinEvent (line 26)
- self in ElenRequestHandlers.__leaveEvent (line 29)
- ctx in ElenRequestHandlers.__leaveEvent (line 29)
- callback in ElenRequestHandlers.__leaveEvent (line 29)
- ctx in ElenRequestHandlers.__leaveEvent (line 29)
- self in ElenRequestHandlers.__getMyEventTop (line 32)
- ctx in ElenRequestHandlers.__getMyEventTop (line 32)
- callback in ElenRequestHandlers.__getMyEventTop (line 32)
- ctx in ElenRequestHandlers.__getMyEventTop (line 32)
- self in ElenRequestHandlers.__getMyLeaderboardPosition (line 35)
- ctx in ElenRequestHandlers.__getMyLeaderboardPosition (line 35)
- callback in ElenRequestHandlers.__getMyLeaderboardPosition (line 35)
- ctx in ElenRequestHandlers.__getMyLeaderboardPosition (line 35)
- ctx in ElenRequestHandlers.__getMyLeaderboardPosition (line 35)
- self in ElenRequestHandlers.__getLeaderboard (line 38)
- ctx in ElenRequestHandlers.__getLeaderboard (line 38)
- callback in ElenRequestHandlers.__getLeaderboard (line 38)
- ctx in ElenRequestHandlers.__getLeaderboard (line 38)
- ctx in ElenRequestHandlers.__getLeaderboard (line 38)
- ctx in ElenRequestHandlers.__getLeaderboard (line 38)
- self in ElenRequestHandlers.__getHangarFlag (line 41)
- ctx in ElenRequestHandlers.__getHangarFlag (line 41)
- callback in ElenRequestHandlers.__getHangarFlag (line 41)
- self in ElenRequestHandlers.__getPlayerProgression (line 44)
- ctx in ElenRequestHandlers.__getPlayerProgression (line 44)
- callback in ElenRequestHandlers.__getPlayerProgression (line 44)
- ctx in ElenRequestHandlers.__getPlayerProgression (line 44)
- ctx in ElenRequestHandlers.__getPlayerProgression (line 44)
