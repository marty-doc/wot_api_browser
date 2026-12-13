# Static script analysis

- Source: scripts/client/holiday_ops/helpers/navigation.py
- Source type: loose
- Package: 
- SHA-1: f4e92b9ba4d90350d55958652b5bfdfa8ffbcc2b
- Status: **SOURCE_PARSED**
- Module: navigation

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _NavigationState — class (line 5)
  - Bases: object
- _NavigationState.__init__ — method (line 7)
  - Arguments: self
- _NavigationState.getCurrentObject — method (line 13)
  - Arguments: self
- _NavigationState.getCurrentMenuName — method (line 16)
  - Arguments: self
- _NavigationState.isCloseMainViewInProcess — property (line 19)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- _NavigationState.setCloseMainViewInProcess — method (line 23)
  - Arguments: self; isClose
- _NavigationState.setCurrentObject — method (line 26)
  - Arguments: self; objectName
- _NavigationState.setCurrentMenuName — method (line 29)
  - Arguments: self; currentMenuName
- HolidayOpsNavigation — class (line 33)
  - Bases: object
- HolidayOpsNavigation._navigationState — assignment (line 34)
- HolidayOpsNavigation.onVSEObjectChanged — assignment (line 35)
- HolidayOpsNavigation.closeMainViewInProcess — classmethod (line 37)
  - Arguments: cls; isClose
  - Decorators: Name(id='classmethod', ctx=Load())
- HolidayOpsNavigation.getCurrentObject — classmethod (line 41)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- HolidayOpsNavigation.setObject — classmethod (line 45)
  - Arguments: cls; name
  - Decorators: Name(id='classmethod', ctx=Load())
- HolidayOpsNavigation.getCurrentMenuName — classmethod (line 50)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- HolidayOpsNavigation.setCurrentMenuName — classmethod (line 54)
  - Arguments: cls; name
  - Decorators: Name(id='classmethod', ctx=Load())
- HolidayOpsNavigation.clear — classmethod (line 58)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- HolidayOpsNavigation.getNavigationState — classmethod (line 66)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())

## Imports and inheritance

- navigation -> __future__ (IMPORTS, line 2)
- navigation -> Event (IMPORTS, line 3)
- navigation._NavigationState -> object (INHERITS, line 5)
- navigation.HolidayOpsNavigation -> object (INHERITS, line 33)

## Function and method calls

- HolidayOpsNavigation -> _NavigationState (line 34)
- HolidayOpsNavigation -> Event.Event (line 35)
- HolidayOpsNavigation.closeMainViewInProcess -> cls._navigationState.setCloseMainViewInProcess (line 39)
- HolidayOpsNavigation.getCurrentObject -> cls._navigationState.getCurrentObject (line 43)
- HolidayOpsNavigation.setObject -> cls._navigationState.setCurrentObject (line 47)
- HolidayOpsNavigation.setObject -> cls.onVSEObjectChanged (line 48)
- HolidayOpsNavigation.getCurrentMenuName -> cls._navigationState.getCurrentMenuName (line 52)
- HolidayOpsNavigation.setCurrentMenuName -> cls._navigationState.setCurrentMenuName (line 56)
- HolidayOpsNavigation.clear -> cls._navigationState.setCurrentMenuName (line 60)
- HolidayOpsNavigation.clear -> cls._navigationState.setCurrentObject (line 61)
- HolidayOpsNavigation.clear -> cls._navigationState.setCloseMainViewInProcess (line 62)
- HolidayOpsNavigation.clear -> cls.onVSEObjectChanged (line 63)

## Attribute access

- self.__currentObject [STORE] (line 8)
- self.__currentMenuName [STORE] (line 9)
- self.__isCloseMainViewInProcess [STORE] (line 10)
- self.__currentObject [LOAD] (line 14)
- self.__currentMenuName [LOAD] (line 17)
- self.__isCloseMainViewInProcess [LOAD] (line 21)
- self.__isCloseMainViewInProcess [STORE] (line 24)
- self.__currentObject [STORE] (line 27)
- self.__currentMenuName [STORE] (line 30)
- Event.Event [LOAD] (line 35)
- cls._navigationState.setCloseMainViewInProcess [LOAD] (line 39)
- cls._navigationState [LOAD] (line 39)
- cls._navigationState.getCurrentObject [LOAD] (line 43)
- cls._navigationState [LOAD] (line 43)
- cls._navigationState.setCurrentObject [LOAD] (line 47)
- cls._navigationState [LOAD] (line 47)
- cls.onVSEObjectChanged [LOAD] (line 48)
- cls._navigationState.getCurrentMenuName [LOAD] (line 52)
- cls._navigationState [LOAD] (line 52)
- cls._navigationState.setCurrentMenuName [LOAD] (line 56)
- cls._navigationState [LOAD] (line 56)
- cls._navigationState.setCurrentMenuName [LOAD] (line 60)
- cls._navigationState [LOAD] (line 60)
- cls._navigationState.setCurrentObject [LOAD] (line 61)
- cls._navigationState [LOAD] (line 61)
- cls._navigationState.setCloseMainViewInProcess [LOAD] (line 62)
- cls._navigationState [LOAD] (line 62)
- cls.onVSEObjectChanged [LOAD] (line 63)
- cls._navigationState [LOAD] (line 68)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in _NavigationState.__init__ (line 8)
- ATTRIBUTE_ASSIGNMENT in _NavigationState.__init__ (line 9)
- ATTRIBUTE_ASSIGNMENT in _NavigationState.__init__ (line 10)
- RETURN in _NavigationState.__init__ (line 11)
- RETURN in _NavigationState.getCurrentObject (line 14)
- RETURN in _NavigationState.getCurrentMenuName (line 17)
- RETURN in _NavigationState.isCloseMainViewInProcess (line 21)
- ATTRIBUTE_ASSIGNMENT in _NavigationState.setCloseMainViewInProcess (line 24)
- ATTRIBUTE_ASSIGNMENT in _NavigationState.setCurrentObject (line 27)
- ATTRIBUTE_ASSIGNMENT in _NavigationState.setCurrentMenuName (line 30)
- RETURN in HolidayOpsNavigation.getCurrentObject (line 43)
- RETURN in HolidayOpsNavigation.getCurrentMenuName (line 52)
- RETURN in HolidayOpsNavigation.setCurrentMenuName (line 56)
- RETURN in HolidayOpsNavigation.clear (line 64)
- RETURN in HolidayOpsNavigation.getNavigationState (line 68)

## Name references

- self in _NavigationState.__init__ (line 8)
- None in _NavigationState.__init__ (line 8)
- self in _NavigationState.__init__ (line 9)
- None in _NavigationState.__init__ (line 9)
- self in _NavigationState.__init__ (line 10)
- False in _NavigationState.__init__ (line 10)
- self in _NavigationState.getCurrentObject (line 14)
- self in _NavigationState.getCurrentMenuName (line 17)
- self in _NavigationState.isCloseMainViewInProcess (line 21)
- self in _NavigationState.setCloseMainViewInProcess (line 24)
- isClose in _NavigationState.setCloseMainViewInProcess (line 24)
- self in _NavigationState.setCurrentObject (line 27)
- objectName in _NavigationState.setCurrentObject (line 27)
- self in _NavigationState.setCurrentMenuName (line 30)
- currentMenuName in _NavigationState.setCurrentMenuName (line 30)
- _NavigationState in HolidayOpsNavigation (line 34)
- Event in HolidayOpsNavigation (line 35)
- cls in HolidayOpsNavigation.closeMainViewInProcess (line 39)
- isClose in HolidayOpsNavigation.closeMainViewInProcess (line 39)
- cls in HolidayOpsNavigation.getCurrentObject (line 43)
- cls in HolidayOpsNavigation.setObject (line 47)
- name in HolidayOpsNavigation.setObject (line 47)
- cls in HolidayOpsNavigation.setObject (line 48)
- name in HolidayOpsNavigation.setObject (line 48)
- cls in HolidayOpsNavigation.getCurrentMenuName (line 52)
- cls in HolidayOpsNavigation.setCurrentMenuName (line 56)
- name in HolidayOpsNavigation.setCurrentMenuName (line 56)
- cls in HolidayOpsNavigation.clear (line 60)
- None in HolidayOpsNavigation.clear (line 60)
- cls in HolidayOpsNavigation.clear (line 61)
- None in HolidayOpsNavigation.clear (line 61)
- cls in HolidayOpsNavigation.clear (line 62)
- False in HolidayOpsNavigation.clear (line 62)
- cls in HolidayOpsNavigation.clear (line 63)
- None in HolidayOpsNavigation.clear (line 63)
- cls in HolidayOpsNavigation.getNavigationState (line 68)
