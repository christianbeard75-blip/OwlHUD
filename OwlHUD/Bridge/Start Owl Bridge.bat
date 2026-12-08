@echo off
title Owl Bridge
cd /d "%~dp0"
where node >nul 2>nul
if errorlevel 1 (
  echo Owl Bridge needs Node.js, which is not on this PC yet.
  echo Get it from https://nodejs.org  ^(the LTS one^), install it, then run this again.
  pause
  exit /b 1
)
node owl-bridge.js
echo.
echo Owl Bridge has stopped.
pause
