# Owl Bridge's voice: reads the answer out loud through the PC's speakers, in one of the voices Windows has installed.
# The words come in on standard input, so nothing in them is ever treated as a command.
param([string]$Voice = '', [int]$Rate = 1, [int]$Volume = 100, [switch]$List)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
if ($List) { $s.GetInstalledVoices() | Where-Object { $_.Enabled } | ForEach-Object { [Console]::Out.WriteLine($_.VoiceInfo.Name) }; exit 0 }
$in = New-Object System.IO.StreamReader([Console]::OpenStandardInput(), [System.Text.Encoding]::UTF8)
$text = $in.ReadToEnd()
if ([string]::IsNullOrWhiteSpace($text)) { exit 0 }
if ($Voice) {
  $match = $s.GetInstalledVoices() | Where-Object { $_.Enabled -and $_.VoiceInfo.Name -like "*$Voice*" } | Select-Object -First 1
  if ($match) { $s.SelectVoice($match.VoiceInfo.Name) }
}
$s.Rate = [Math]::Max(-10, [Math]::Min(10, $Rate))
$s.Volume = [Math]::Max(0, [Math]::Min(100, $Volume))
$s.Speak($text)
