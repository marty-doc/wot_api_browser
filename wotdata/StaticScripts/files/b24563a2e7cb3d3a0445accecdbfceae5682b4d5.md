# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/battle/pve_base/status_notifications/panel.pyc
- Source type: loose
- Package: 
- SHA-1: 731edbffb48206a496b7a6490226eff429e2347e
- Status: **BYTECODE_DECOMPILED**
- Module: panel

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 12)
- _PveHighPriorityGroup — class (line 14)
  - Bases: components.StatusNotificationsGroup
- _PveHighPriorityGroup.__init__ — method (line 16)
  - Arguments: self; updateCallback
- PveStatusNotificationTimerPanel — class (line 24)
  - Bases: StatusNotificationTimerPanel
- PveStatusNotificationTimerPanel._generateItems — method (line 26)
  - Arguments: self
- PveStatusNotificationTimerPanel._generateItems.items — assignment (line 27)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings — method (line 30)
  - Arguments: self
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.data — assignment (line 31)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.link — assignment (line 32)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.link — assignment (line 34)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.player — assignment (line 37)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.liftOverEnabled — assignment (line 38)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.overturnedIcon — assignment (line 40)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.overturnedColor — assignment (line 41)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.iconOffsetY — assignment (line 42)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.overturnedIcon — assignment (line 44)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.overturnedColor — assignment (line 45)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.iconOffsetY — assignment (line 46)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings.link — assignment (line 49)

## Imports and inheritance

- panel -> __future__ (IMPORTS, line 2)
- panel -> logging (IMPORTS, line 3)
- panel -> BigWorld (IMPORTS, line 4)
- panel -> arena_bonus_type_caps (IMPORTS, line 5)
- panel -> gui.Scaleform.daapi.view.battle.shared.status_notifications (IMPORTS, line 6)
- panel -> gui.Scaleform.daapi.view.battle.shared.status_notifications (IMPORTS, line 7)
- panel -> gui.Scaleform.daapi.view.battle.shared.status_notifications.panel (IMPORTS, line 8)
- panel -> gui.Scaleform.genConsts.BATTLE_NOTIFICATIONS_TIMER_COLORS (IMPORTS, line 9)
- panel -> gui.Scaleform.genConsts.BATTLE_NOTIFICATIONS_TIMER_LINKAGES (IMPORTS, line 10)
- panel -> gui.Scaleform.genConsts.BATTLE_NOTIFICATIONS_TIMER_TYPES (IMPORTS, line 11)
- panel._PveHighPriorityGroup -> components.StatusNotificationsGroup (INHERITS, line 14)
- panel.PveStatusNotificationTimerPanel -> StatusNotificationTimerPanel (INHERITS, line 24)

## Function and method calls

- panel -> logging.getLogger (line 12)
- _PveHighPriorityGroup.__init__ -> super().__init__ (line 17)
- _PveHighPriorityGroup.__init__ -> super (line 17)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> super()._generateNotificationTimerSettings (line 31)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> super (line 31)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> self._addNotificationTimerSetting (line 33)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> self._addNotificationTimerSetting (line 35)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> self._addNotificationTimerSetting (line 36)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> BigWorld.player (line 37)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> player.hasBonusCap (line 38)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> self._addNotificationTimerSetting (line 47)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> self._addNotificationTimerSetting (line 48)
- PveStatusNotificationTimerPanel._generateNotificationTimerSettings -> self._addNotificationTimerSetting (line 50)

## Attribute access

- logging.getLogger [LOAD] (line 12)
- super().__init__ [LOAD] (line 17)
- sn_items.DrownSN [LOAD] (line 17)
- sn_items.FireSN [LOAD] (line 18)
- sn_items.StaticDeathZoneSN [LOAD] (line 19)
- sn_items.OverturnedSN [LOAD] (line 20)
- sn_items.HalfOverturnedSN [LOAD] (line 21)
- sn_items.StunSN [LOAD] (line 27)
- super()._generateNotificationTimerSettings [LOAD] (line 31)
- _LINKS.STATUS_NOTIFICATION_TIMER [LOAD] (line 32)
- self._addNotificationTimerSetting [LOAD] (line 33)
- _TYPES.SECTOR_AIRSTRIKE [LOAD] (line 33)
- _LINKS.AIRSTRIKE_ICON [LOAD] (line 33)
- _COLORS.YELLOW [LOAD] (line 33)
- _LINKS.DESTROY_TIMER_UI [LOAD] (line 34)
- self._addNotificationTimerSetting [LOAD] (line 35)
- _TYPES.FIRE [LOAD] (line 35)
- _LINKS.FIRE_ICON [LOAD] (line 35)
- self._addNotificationTimerSetting [LOAD] (line 36)
- _TYPES.DROWN [LOAD] (line 36)
- _LINKS.DROWN_ICON [LOAD] (line 36)
- BigWorld.player [LOAD] (line 37)
- player.hasBonusCap [LOAD] (line 38)
- ARENA_BONUS_TYPE_CAPS.LIFT_OVER [LOAD] (line 38)
- _LINKS.OVERTURNED_GREEN_ICON [LOAD] (line 40)
- _COLORS.GREEN [LOAD] (line 41)
- _LINKS.OVERTURNED_ICON [LOAD] (line 44)
- _COLORS.ORANGE [LOAD] (line 45)
- self._addNotificationTimerSetting [LOAD] (line 47)
- _TYPES.OVERTURNED [LOAD] (line 47)
- self._addNotificationTimerSetting [LOAD] (line 48)
- _TYPES.HALF_OVERTURNED [LOAD] (line 48)
- _LINKS.SECONDARY_TIMER_UI [LOAD] (line 49)
- self._addNotificationTimerSetting [LOAD] (line 50)
- _TYPES.STUN [LOAD] (line 50)
- _LINKS.STUN_ICON [LOAD] (line 50)

## Control flow and exception handling

- RETURN in PveStatusNotificationTimerPanel._generateItems (line 28)
- IF in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 39)
- RETURN in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 51)

## Name references

- logging in panel (line 12)
- __name__ in panel (line 12)
- super in _PveHighPriorityGroup.__init__ (line 17)
- _PveHighPriorityGroup in _PveHighPriorityGroup.__init__ (line 17)
- self in _PveHighPriorityGroup.__init__ (line 17)
- sn_items in _PveHighPriorityGroup.__init__ (line 17)
- sn_items in _PveHighPriorityGroup.__init__ (line 18)
- sn_items in _PveHighPriorityGroup.__init__ (line 19)
- sn_items in _PveHighPriorityGroup.__init__ (line 20)
- sn_items in _PveHighPriorityGroup.__init__ (line 21)
- updateCallback in _PveHighPriorityGroup.__init__ (line 21)
- _PveHighPriorityGroup in PveStatusNotificationTimerPanel._generateItems (line 27)
- sn_items in PveStatusNotificationTimerPanel._generateItems (line 27)
- items in PveStatusNotificationTimerPanel._generateItems (line 28)
- super in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 31)
- PveStatusNotificationTimerPanel in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 31)
- self in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 31)
- _LINKS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 32)
- self in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 33)
- data in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 33)
- _TYPES in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 33)
- _LINKS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 33)
- link in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 33)
- _COLORS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 33)
- _LINKS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 34)
- self in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 35)
- data in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 35)
- _TYPES in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 35)
- _LINKS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 35)
- link in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 35)
- self in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 36)
- data in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 36)
- _TYPES in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 36)
- _LINKS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 36)
- link in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 36)
- BigWorld in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 37)
- player in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 38)
- player in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 38)
- ARENA_BONUS_TYPE_CAPS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 38)
- False in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 38)
- liftOverEnabled in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 39)
- _LINKS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 40)
- _COLORS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 41)
- _LINKS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 44)
- _COLORS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 45)
- self in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 47)
- data in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 47)
- _TYPES in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 47)
- overturnedIcon in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 47)
- link in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 47)
- overturnedColor in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 47)
- iconOffsetY in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 47)
- self in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 48)
- data in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 48)
- _TYPES in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 48)
- overturnedIcon in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 48)
- link in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 48)
- overturnedColor in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 48)
- iconOffsetY in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 48)
- _LINKS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 49)
- self in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 50)
- data in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 50)
- _TYPES in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 50)
- _LINKS in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 50)
- link in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 50)
- data in PveStatusNotificationTimerPanel._generateNotificationTimerSettings (line 51)
