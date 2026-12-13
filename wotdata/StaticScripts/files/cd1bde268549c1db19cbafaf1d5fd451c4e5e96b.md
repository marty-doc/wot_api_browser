# Static script analysis

- Source: scripts/client/web/cache/web_downloader.py
- Source type: loose
- Package: 
- SHA-1: 503acc62985cfd241a5819a6a3aea69a98a7fa8f
- Status: **SOURCE_PARSED**
- Module: web_downloader

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- WebDownloader — class (line 10)
  - Bases: IDownloader
- WebDownloader.__init__ — method (line 12)
  - Arguments: self; workersLimit; queueLimit
  - Defaults: Attribute(value=Name(id='threads', ctx=Load()), attr='INFINITE_QUEUE_SIZE', ctx=Load())
- WebDownloader.stopped — property (line 17)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- WebDownloader.close — method (line 21)
  - Arguments: self
- WebDownloader.downloadLowPriority — method (line 27)
  - Arguments: self; url; callback
- WebDownloader.download — method (line 31)
  - Arguments: self; url; callback
- WebDownloader.setPause — method (line 35)
  - Arguments: self; value
- WebDownloader.__onDownload — method (line 38)
  - Arguments: self; url; callback; data; lastModified; expires

## Imports and inheritance

- web_downloader -> __future__ (IMPORTS, line 2)
- web_downloader -> time (IMPORTS, line 3)
- web_downloader -> functools (IMPORTS, line 4)
- web_downloader -> helpers (IMPORTS, line 5)
- web_downloader -> gui.shared.RemoteDataDownloader (IMPORTS, line 6)
- web_downloader -> helpers.web.downloader (IMPORTS, line 7)
- web_downloader -> shared_utils (IMPORTS, line 8)
- web_downloader.WebDownloader -> IDownloader (INHERITS, line 10)

## Function and method calls

- WebDownloader.__init__ -> threads.ThreadPool (line 13)
- WebDownloader.__init__ -> self.__worker.start (line 14)
- WebDownloader.close -> self.__worker.stop (line 23)
- WebDownloader.downloadLowPriority -> self.__worker.putLowPriorityJob (line 28)
- WebDownloader.downloadLowPriority -> _HttpOpenUrlJob (line 28)
- WebDownloader.downloadLowPriority -> partial (line 28)
- WebDownloader.download -> self.__worker.putJob (line 32)
- WebDownloader.download -> _HttpOpenUrlJob (line 32)
- WebDownloader.download -> partial (line 32)
- WebDownloader.__onDownload -> time.sleep (line 40)
- WebDownloader.__onDownload -> nextTick() (line 42)
- WebDownloader.__onDownload -> nextTick (line 42)
- WebDownloader.__onDownload -> partial (line 42)

## Attribute access

- self.__worker [STORE] (line 13)
- threads.ThreadPool [LOAD] (line 13)
- self.__worker.start [LOAD] (line 14)
- self.__worker [LOAD] (line 14)
- self.__paused [STORE] (line 15)
- self.__worker [LOAD] (line 19)
- self.__worker [LOAD] (line 22)
- self.__worker.stop [LOAD] (line 23)
- self.__worker [LOAD] (line 23)
- self.__worker [STORE] (line 24)
- self.__worker.putLowPriorityJob [LOAD] (line 28)
- self.__worker [LOAD] (line 28)
- self.__onDownload [LOAD] (line 28)
- self.__worker.putJob [LOAD] (line 32)
- self.__worker [LOAD] (line 32)
- self.__onDownload [LOAD] (line 32)
- self.__paused [STORE] (line 36)
- self.__paused [LOAD] (line 39)
- time.sleep [LOAD] (line 40)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in WebDownloader.__init__ (line 13)
- ATTRIBUTE_ASSIGNMENT in WebDownloader.__init__ (line 15)
- RETURN in WebDownloader.stopped (line 19)
- IF in WebDownloader.close (line 22)
- ATTRIBUTE_ASSIGNMENT in WebDownloader.close (line 24)
- RETURN in WebDownloader.close (line 25)
- RETURN in WebDownloader.downloadLowPriority (line 29)
- RETURN in WebDownloader.download (line 33)
- ATTRIBUTE_ASSIGNMENT in WebDownloader.setPause (line 36)
- WHILE in WebDownloader.__onDownload (line 39)

## Name references

- self in WebDownloader.__init__ (line 13)
- threads in WebDownloader.__init__ (line 13)
- workersLimit in WebDownloader.__init__ (line 13)
- queueLimit in WebDownloader.__init__ (line 13)
- self in WebDownloader.__init__ (line 14)
- self in WebDownloader.__init__ (line 15)
- False in WebDownloader.__init__ (line 15)
- self in WebDownloader.stopped (line 19)
- None in WebDownloader.stopped (line 19)
- self in WebDownloader.close (line 22)
- self in WebDownloader.close (line 23)
- self in WebDownloader.close (line 24)
- None in WebDownloader.close (line 24)
- self in WebDownloader.downloadLowPriority (line 28)
- _HttpOpenUrlJob in WebDownloader.downloadLowPriority (line 28)
- url in WebDownloader.downloadLowPriority (line 28)
- None in WebDownloader.downloadLowPriority (line 28)
- partial in WebDownloader.downloadLowPriority (line 28)
- self in WebDownloader.downloadLowPriority (line 28)
- url in WebDownloader.downloadLowPriority (line 28)
- callback in WebDownloader.downloadLowPriority (line 28)
- self in WebDownloader.download (line 32)
- _HttpOpenUrlJob in WebDownloader.download (line 32)
- url in WebDownloader.download (line 32)
- None in WebDownloader.download (line 32)
- partial in WebDownloader.download (line 32)
- self in WebDownloader.download (line 32)
- url in WebDownloader.download (line 32)
- callback in WebDownloader.download (line 32)
- self in WebDownloader.setPause (line 36)
- value in WebDownloader.setPause (line 36)
- self in WebDownloader.__onDownload (line 39)
- time in WebDownloader.__onDownload (line 40)
- nextTick in WebDownloader.__onDownload (line 42)
- partial in WebDownloader.__onDownload (line 42)
- callback in WebDownloader.__onDownload (line 42)
- url in WebDownloader.__onDownload (line 42)
- data in WebDownloader.__onDownload (line 42)
