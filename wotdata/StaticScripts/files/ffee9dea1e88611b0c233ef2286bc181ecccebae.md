# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/BadgesPageMeta.py
- Source type: loose
- Package: 
- SHA-1: c233e3cbee9d1c27f74446ed8a9896ffecb946c8
- Status: **SOURCE_PARSED**
- Module: BadgesPageMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BadgesPageMeta — class (line 4)
  - Bases: WrapperViewMeta
- BadgesPageMeta.onBackClick — method (line 6)
  - Arguments: self
- BadgesPageMeta.onSelectBadge — method (line 9)
  - Arguments: self; badgeID
- BadgesPageMeta.onDeselectBadge — method (line 12)
  - Arguments: self
- BadgesPageMeta.onSelectSuffixBadge — method (line 15)
  - Arguments: self; badgeID
- BadgesPageMeta.onDeselectSuffixBadge — method (line 18)
  - Arguments: self
- BadgesPageMeta.onDummyButtonPress — method (line 21)
  - Arguments: self
- BadgesPageMeta.as_setStaticDataS — method (line 24)
  - Arguments: self; data
- BadgesPageMeta.as_setReceivedBadgesS — method (line 28)
  - Arguments: self; data
- BadgesPageMeta.as_setNotReceivedBadgesS — method (line 32)
  - Arguments: self; data
- BadgesPageMeta.as_setSelectedBadgeS — method (line 36)
  - Arguments: self; data; selected
- BadgesPageMeta.as_setBadgeSuffixS — method (line 40)
  - Arguments: self; data

## Imports and inheritance

- BadgesPageMeta -> gui.Scaleform.daapi.view.meta.WrapperViewMeta (IMPORTS, line 2)
- BadgesPageMeta.BadgesPageMeta -> WrapperViewMeta (INHERITS, line 4)

## Function and method calls

- BadgesPageMeta.onBackClick -> self._printOverrideError (line 7)
- BadgesPageMeta.onSelectBadge -> self._printOverrideError (line 10)
- BadgesPageMeta.onDeselectBadge -> self._printOverrideError (line 13)
- BadgesPageMeta.onSelectSuffixBadge -> self._printOverrideError (line 16)
- BadgesPageMeta.onDeselectSuffixBadge -> self._printOverrideError (line 19)
- BadgesPageMeta.onDummyButtonPress -> self._printOverrideError (line 22)
- BadgesPageMeta.as_setStaticDataS -> self._isDAAPIInited (line 25)
- BadgesPageMeta.as_setStaticDataS -> self.flashObject.as_setStaticData (line 26)
- BadgesPageMeta.as_setReceivedBadgesS -> self._isDAAPIInited (line 29)
- BadgesPageMeta.as_setReceivedBadgesS -> self.flashObject.as_setReceivedBadges (line 30)
- BadgesPageMeta.as_setNotReceivedBadgesS -> self._isDAAPIInited (line 33)
- BadgesPageMeta.as_setNotReceivedBadgesS -> self.flashObject.as_setNotReceivedBadges (line 34)
- BadgesPageMeta.as_setSelectedBadgeS -> self._isDAAPIInited (line 37)
- BadgesPageMeta.as_setSelectedBadgeS -> self.flashObject.as_setSelectedBadge (line 38)
- BadgesPageMeta.as_setBadgeSuffixS -> self._isDAAPIInited (line 41)
- BadgesPageMeta.as_setBadgeSuffixS -> self.flashObject.as_setBadgeSuffix (line 42)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._printOverrideError [LOAD] (line 13)
- self._printOverrideError [LOAD] (line 16)
- self._printOverrideError [LOAD] (line 19)
- self._printOverrideError [LOAD] (line 22)
- self._isDAAPIInited [LOAD] (line 25)
- self.flashObject.as_setStaticData [LOAD] (line 26)
- self.flashObject [LOAD] (line 26)
- self._isDAAPIInited [LOAD] (line 29)
- self.flashObject.as_setReceivedBadges [LOAD] (line 30)
- self.flashObject [LOAD] (line 30)
- self._isDAAPIInited [LOAD] (line 33)
- self.flashObject.as_setNotReceivedBadges [LOAD] (line 34)
- self.flashObject [LOAD] (line 34)
- self._isDAAPIInited [LOAD] (line 37)
- self.flashObject.as_setSelectedBadge [LOAD] (line 38)
- self.flashObject [LOAD] (line 38)
- self._isDAAPIInited [LOAD] (line 41)
- self.flashObject.as_setBadgeSuffix [LOAD] (line 42)
- self.flashObject [LOAD] (line 42)

## Control flow and exception handling

- IF in BadgesPageMeta.as_setStaticDataS (line 25)
- RETURN in BadgesPageMeta.as_setStaticDataS (line 26)
- IF in BadgesPageMeta.as_setReceivedBadgesS (line 29)
- RETURN in BadgesPageMeta.as_setReceivedBadgesS (line 30)
- IF in BadgesPageMeta.as_setNotReceivedBadgesS (line 33)
- RETURN in BadgesPageMeta.as_setNotReceivedBadgesS (line 34)
- IF in BadgesPageMeta.as_setSelectedBadgeS (line 37)
- RETURN in BadgesPageMeta.as_setSelectedBadgeS (line 38)
- IF in BadgesPageMeta.as_setBadgeSuffixS (line 41)
- RETURN in BadgesPageMeta.as_setBadgeSuffixS (line 42)

## Name references

- self in BadgesPageMeta.onBackClick (line 7)
- self in BadgesPageMeta.onSelectBadge (line 10)
- self in BadgesPageMeta.onDeselectBadge (line 13)
- self in BadgesPageMeta.onSelectSuffixBadge (line 16)
- self in BadgesPageMeta.onDeselectSuffixBadge (line 19)
- self in BadgesPageMeta.onDummyButtonPress (line 22)
- self in BadgesPageMeta.as_setStaticDataS (line 25)
- self in BadgesPageMeta.as_setStaticDataS (line 26)
- data in BadgesPageMeta.as_setStaticDataS (line 26)
- self in BadgesPageMeta.as_setReceivedBadgesS (line 29)
- self in BadgesPageMeta.as_setReceivedBadgesS (line 30)
- data in BadgesPageMeta.as_setReceivedBadgesS (line 30)
- self in BadgesPageMeta.as_setNotReceivedBadgesS (line 33)
- self in BadgesPageMeta.as_setNotReceivedBadgesS (line 34)
- data in BadgesPageMeta.as_setNotReceivedBadgesS (line 34)
- self in BadgesPageMeta.as_setSelectedBadgeS (line 37)
- self in BadgesPageMeta.as_setSelectedBadgeS (line 38)
- data in BadgesPageMeta.as_setSelectedBadgeS (line 38)
- selected in BadgesPageMeta.as_setSelectedBadgeS (line 38)
- self in BadgesPageMeta.as_setBadgeSuffixS (line 41)
- self in BadgesPageMeta.as_setBadgeSuffixS (line 42)
- data in BadgesPageMeta.as_setBadgeSuffixS (line 42)
