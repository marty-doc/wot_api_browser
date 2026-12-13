# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/battle/shared/tab_content.py
- Source type: loose
- Package: 
- SHA-1: 7eef6bfd8a6c4b83a3db9531fc1f8a26eac7d489
- Status: **SOURCE_PARSED**
- Module: tab_content

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TabContent — class (line 7)
  - Bases: TabContentMeta
- TabContent._onPopulate — method (line 9)
  - Arguments: self
- TabContent._makeInjectView — method (line 12)
  - Arguments: self
- TabContent.onTabChanged — method (line 16)
  - Arguments: self; tabAlias

## Imports and inheritance

- tab_content -> __future__ (IMPORTS, line 2)
- tab_content -> gui.Scaleform.daapi.view.meta.TabContentMeta (IMPORTS, line 3)
- tab_content -> gui.impl.battle.battle_page.tab_view (IMPORTS, line 4)
- tab_content -> gui.impl.gen (IMPORTS, line 5)
- tab_content.TabContent -> TabContentMeta (INHERITS, line 7)

## Function and method calls

- TabContent._onPopulate -> self._createInjectView (line 10)
- TabContent._makeInjectView -> TabView (line 13)
- TabContent._makeInjectView -> R.views.battle.battle_page.TabView (line 13)
- TabContent.onTabChanged -> self.__view.handleTabChange (line 17)

## Attribute access

- self._createInjectView [LOAD] (line 10)
- self.__view [STORE] (line 13)
- R.views.battle.battle_page.TabView [LOAD] (line 13)
- R.views.battle.battle_page [LOAD] (line 13)
- R.views.battle [LOAD] (line 13)
- R.views [LOAD] (line 13)
- self.__view [LOAD] (line 14)
- self.__view.handleTabChange [LOAD] (line 17)
- self.__view [LOAD] (line 17)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in TabContent._makeInjectView (line 13)
- RETURN in TabContent._makeInjectView (line 14)

## Name references

- self in TabContent._onPopulate (line 10)
- self in TabContent._makeInjectView (line 13)
- TabView in TabContent._makeInjectView (line 13)
- R in TabContent._makeInjectView (line 13)
- self in TabContent._makeInjectView (line 14)
- self in TabContent.onTabChanged (line 17)
- tabAlias in TabContent.onTabChanged (line 17)
