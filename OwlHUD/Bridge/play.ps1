# Plays one sound file (the owl's ElevenLabs voice) through the PC's speakers and waits until it has finished.
param([Parameter(Mandatory = $true)][string]$File)
$ErrorActionPreference = 'Stop'
Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public static class OwlMouth {
  [DllImport("winmm.dll", CharSet = CharSet.Unicode)] static extern int mciSendString(string cmd, StringBuilder ret, int len, IntPtr hwnd);
  public static int Mci(string cmd) { return mciSendString(cmd, null, 0, IntPtr.Zero); }
}
"@
[OwlMouth]::Mci('close owlplay') | Out-Null
$err = [OwlMouth]::Mci('open "' + $File + '" type mpegvideo alias owlplay')
if ($err -ne 0) { [Console]::Error.WriteLine("could not open the sound ($err)"); exit 1 }
try { [OwlMouth]::Mci('play owlplay wait') | Out-Null } finally { [OwlMouth]::Mci('close owlplay') | Out-Null }
