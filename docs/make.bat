@ECHO OFF

pushd %~dp0

if "%SPHINXBUILD%" == "" (
    set SPHINXBUILD=sphinx-build
)
if "%SPHINXAPIDOC%" == "" (
    set SPHINXAPIDOC=sphinx-apidoc
)
set SOURCEDIR=source
set BUILDDIR=_build
set APIDIR=%SOURCEDIR%\api
set PACKAGEDIR=..\src\TornAPIWrapper
set PACKAGEEXCLUDES=..\src\TornAPIWrapper.egg-info

if "%1" == "" goto help
if /I "%1" == "api" goto api
if /I "%1" == "html" goto html

%SPHINXBUILD% -M %1 %SOURCEDIR% %BUILDDIR% --keep-going %SPHINXOPTS%
goto end

:api
if exist "%APIDIR%" rmdir /s /q "%APIDIR%"
%SPHINXAPIDOC% --force --module-first --separate --output-dir "%APIDIR%" "%PACKAGEDIR%" "%PACKAGEEXCLUDES%"
goto end

:html
call %0 api
%SPHINXBUILD% -M html %SOURCEDIR% %BUILDDIR% --keep-going %SPHINXOPTS%
goto end

:help
%SPHINXBUILD% -M help %SOURCEDIR% %BUILDDIR% %SPHINXOPTS%

:end
popd
