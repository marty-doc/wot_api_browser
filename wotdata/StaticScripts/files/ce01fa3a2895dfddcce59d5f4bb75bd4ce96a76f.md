# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAchievementPage.py
- Source type: loose
- Package: 
- SHA-1: f73a80d73627a8c021acf2405116255a589c3ab1
- Status: **SOURCE_PARSED**
- Module: ProfileAchievementPage

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ProfileAchievementPage — class (line 7)
  - Bases: InjectComponentAdaptor
- ProfileAchievementPage.__init__ — method (line 9)
  - Arguments: self
- ProfileAchievementPage._makeInjectView — method (line 18)
  - Arguments: self
- ProfileAchievementPage._makeInjectView.ctx — assignment (line 19)
- ProfileAchievementPage.onSectionActivated — method (line 23)
  - Arguments: self
- ProfileAchievementPage.onSectionDeactivated — method (line 26)
  - Arguments: self

## Imports and inheritance

- ProfileAchievementPage -> __future__ (IMPORTS, line 2)
- ProfileAchievementPage -> gui.Scaleform.framework.entities.inject_component_adaptor (IMPORTS, line 3)
- ProfileAchievementPage -> gui.Scaleform.daapi.settings.views (IMPORTS, line 4)
- ProfileAchievementPage -> gui.impl.lobby.achievements.achievements_main_view (IMPORTS, line 5)
- ProfileAchievementPage.ProfileAchievementPage -> InjectComponentAdaptor (INHERITS, line 7)

## Function and method calls

- ProfileAchievementPage.__init__ -> len (line 11)
- ProfileAchievementPage.__init__ -> args.get (line 12)
- ProfileAchievementPage.__init__ -> super().__init__ (line 15)
- ProfileAchievementPage.__init__ -> super (line 15)
- ProfileAchievementPage._makeInjectView -> AchievementsViewCtx (line 19)
- ProfileAchievementPage._makeInjectView -> AchievementMainView (line 20)

## Attribute access

- self.__userID [STORE] (line 10)
- self.__closeCallback [STORE] (line 12)
- args.get [LOAD] (line 12)
- self.__closeCallback [STORE] (line 14)
- super().__init__ [LOAD] (line 15)
- VIEW_ALIAS.PROFILE_ACHIEVEMENTS_PAGE [LOAD] (line 19)
- self.__userID [LOAD] (line 19)
- self.__closeCallback [LOAD] (line 19)
- self.__view [STORE] (line 20)
- self.__view [LOAD] (line 21)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ProfileAchievementPage.__init__ (line 10)
- IF in ProfileAchievementPage.__init__ (line 11)
- ATTRIBUTE_ASSIGNMENT in ProfileAchievementPage.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in ProfileAchievementPage.__init__ (line 14)
- RETURN in ProfileAchievementPage.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in ProfileAchievementPage._makeInjectView (line 20)
- RETURN in ProfileAchievementPage._makeInjectView (line 21)

## Name references

- self in ProfileAchievementPage.__init__ (line 10)
- args in ProfileAchievementPage.__init__ (line 10)
- len in ProfileAchievementPage.__init__ (line 11)
- args in ProfileAchievementPage.__init__ (line 11)
- args in ProfileAchievementPage.__init__ (line 11)
- self in ProfileAchievementPage.__init__ (line 12)
- args in ProfileAchievementPage.__init__ (line 12)
- self in ProfileAchievementPage.__init__ (line 14)
- None in ProfileAchievementPage.__init__ (line 14)
- super in ProfileAchievementPage.__init__ (line 15)
- ProfileAchievementPage in ProfileAchievementPage.__init__ (line 15)
- self in ProfileAchievementPage.__init__ (line 15)
- AchievementsViewCtx in ProfileAchievementPage._makeInjectView (line 19)
- VIEW_ALIAS in ProfileAchievementPage._makeInjectView (line 19)
- self in ProfileAchievementPage._makeInjectView (line 19)
- self in ProfileAchievementPage._makeInjectView (line 19)
- self in ProfileAchievementPage._makeInjectView (line 20)
- AchievementMainView in ProfileAchievementPage._makeInjectView (line 20)
- ctx in ProfileAchievementPage._makeInjectView (line 20)
- self in ProfileAchievementPage._makeInjectView (line 21)
