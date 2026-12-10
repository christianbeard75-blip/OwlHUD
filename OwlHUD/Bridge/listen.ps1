# Owl Bridge's ears: records the default microphone to a WAV file, from the beep until you have stopped talking (or a
# time limit). It runs only when you press talk in the game, and the bridge deletes the file as soon as it has the words.
#   prints:  DONE spoke=<True|False> ms=<length> peak=<loudest> floor=<background> gate=<what counted as speech>
# With -Open (the open microphone, which runs only while you have it switched on in the game) there is no starting beep:
# it waits for you to start talking, prints SPEECH at that moment, and keeps only what you said, not the silence before it.
param([Parameter(Mandatory = $true)][string]$Out, [int]$MaxSec = 15, [int]$QuietMs = 1200, [int]$WaitSec = 5, [switch]$Open, [int]$Gate = 0, [int]$Beep = 1)
$ErrorActionPreference = 'Stop'
Add-Type -TypeDefinition @"
using System;
using System.IO;
using System.Runtime.InteropServices;
using System.Threading;

public static class OwlEar {
  [StructLayout(LayoutKind.Sequential)] struct WAVEFORMATEX { public ushort tag, channels; public uint rate, bytesPerSec; public ushort align, bits, extra; }
  [StructLayout(LayoutKind.Sequential)] struct WAVEHDR { public IntPtr data; public uint length, recorded; public IntPtr user; public uint flags, loops; public IntPtr next; public IntPtr reserved; }
  [DllImport("winmm.dll")] static extern int waveInOpen(out IntPtr h, uint device, ref WAVEFORMATEX f, IntPtr cb, IntPtr inst, uint flags);
  [DllImport("winmm.dll")] static extern int waveInPrepareHeader(IntPtr h, IntPtr hdr, uint size);
  [DllImport("winmm.dll")] static extern int waveInUnprepareHeader(IntPtr h, IntPtr hdr, uint size);
  [DllImport("winmm.dll")] static extern int waveInAddBuffer(IntPtr h, IntPtr hdr, uint size);
  [DllImport("winmm.dll")] static extern int waveInStart(IntPtr h);
  [DllImport("winmm.dll")] static extern int waveInReset(IntPtr h);
  [DllImport("winmm.dll")] static extern int waveInClose(IntPtr h);
  const int RATE = 16000, CHUNK = 3200, BUFFERS = 6;      // a chunk is a tenth of a second

  public static string Record(string file, int maxSec, int quietMs, int waitSec, bool open, int minGate) {
    WAVEFORMATEX f = new WAVEFORMATEX();
    f.tag = 1; f.channels = 1; f.rate = RATE; f.bits = 16; f.align = 2; f.bytesPerSec = RATE * 2; f.extra = 0;
    IntPtr h;
    int err = waveInOpen(out h, 0xFFFFFFFF, ref f, IntPtr.Zero, IntPtr.Zero, 0);
    if (err != 0) throw new Exception("could not open the microphone (" + err + "). Is one plugged in and allowed for desktop apps?");
    uint size = (uint)Marshal.SizeOf(typeof(WAVEHDR));
    IntPtr[] hdrs = new IntPtr[BUFFERS];
    IntPtr[] bufs = new IntPtr[BUFFERS];
    MemoryStream pcm = new MemoryStream();
    bool spoke = false; double floor = 0, peak = 0, gate = Math.Max(250, minGate); int chunks = 0, quiet = 0, loud = 0, kept = 0;
    System.Collections.Generic.Queue<byte[]> before = new System.Collections.Generic.Queue<byte[]>();      // open: the half second before you spoke
    try {
      for (int i = 0; i < BUFFERS; i++) {
        bufs[i] = Marshal.AllocHGlobal(CHUNK);
        hdrs[i] = Marshal.AllocHGlobal((int)size);
        WAVEHDR w = new WAVEHDR(); w.data = bufs[i]; w.length = CHUNK;
        Marshal.StructureToPtr(w, hdrs[i], false);
        waveInPrepareHeader(h, hdrs[i], size);
        waveInAddBuffer(h, hdrs[i], size);
      }
      waveInStart(h);
      byte[] tmp = new byte[CHUNK];
      int next = 0;
      DateTime began = DateTime.UtcNow;
      while ((DateTime.UtcNow - began).TotalSeconds < (open && !spoke ? waitSec + 1 : maxSec)) {
        WAVEHDR w = (WAVEHDR)Marshal.PtrToStructure(hdrs[next], typeof(WAVEHDR));
        if ((w.flags & 1) == 0) { Thread.Sleep(15); continue; }             // not filled yet
        int n = (int)Math.Min(w.recorded, (uint)CHUNK);
        Marshal.Copy(bufs[next], tmp, 0, n);
        if (!open || spoke) { pcm.Write(tmp, 0, n); kept++; }
        else { byte[] copy = new byte[n]; Array.Copy(tmp, copy, n); before.Enqueue(copy); while (before.Count > 6) before.Dequeue(); }
        double sum = 0; int count = n / 2;
        for (int i = 0; i + 1 < n; i += 2) { short s = (short)(tmp[i] | (tmp[i + 1] << 8)); sum += (double)s * s; }
        double rms = count > 0 ? Math.Sqrt(sum / count) : 0;
        if (rms > peak) peak = rms;
        chunks++;
        if (chunks <= 3) { if (rms > floor) floor = rms; gate = Math.Min(Math.Max(floor * 2.5, Math.Max(250, minGate)), Math.Max(1500, minGate)); }   // the room, before you start
        if (open && !spoke) {
          // three tenths of a second of sound, close together, is someone talking; a click or a bump is not
          if (rms > gate) loud += 2; else if (loud > 0) loud--;
          if (loud >= 6) {
            spoke = true; quiet = 0; began = DateTime.UtcNow;
            while (before.Count > 0) { byte[] b = before.Dequeue(); pcm.Write(b, 0, b.Length); kept++; }
            Console.Out.WriteLine("SPEECH"); Console.Out.Flush();
          }
          else if (chunks * 100 >= waitSec * 1000) break;                    // nobody spoke
        }
        else if (rms > gate) { spoke = true; quiet = 0; }
        else if (spoke) { quiet += 100; if (quiet >= quietMs) break; }
        else if (chunks * 100 >= waitSec * 1000) break;                      // nobody spoke
        waveInAddBuffer(h, hdrs[next], size);
        next = (next + 1) % BUFFERS;
      }
    } finally {
      waveInReset(h);
      for (int i = 0; i < BUFFERS; i++) {
        if (hdrs[i] != IntPtr.Zero) { waveInUnprepareHeader(h, hdrs[i], size); Marshal.FreeHGlobal(hdrs[i]); }
        if (bufs[i] != IntPtr.Zero) Marshal.FreeHGlobal(bufs[i]);
      }
      waveInClose(h);
    }
    byte[] data = pcm.ToArray();
    using (BinaryWriter bw = new BinaryWriter(File.Create(file))) {
      bw.Write(new char[] { 'R', 'I', 'F', 'F' }); bw.Write(36 + data.Length); bw.Write(new char[] { 'W', 'A', 'V', 'E' });
      bw.Write(new char[] { 'f', 'm', 't', ' ' }); bw.Write(16); bw.Write((short)1); bw.Write((short)1); bw.Write(RATE); bw.Write(RATE * 2); bw.Write((short)2); bw.Write((short)16);
      bw.Write(new char[] { 'd', 'a', 't', 'a' }); bw.Write(data.Length); bw.Write(data);
    }
    return "DONE spoke=" + spoke + " ms=" + ((open ? kept : chunks) * 100) + " peak=" + (int)peak + " floor=" + (int)floor + " gate=" + (int)gate;
  }
}
"@
if (-not $Open) { try { [Console]::Beep(880, 90) } catch { } }
$line = [OwlEar]::Record($Out, $MaxSec, $QuietMs, $WaitSec, [bool]$Open, $Gate)
if ((-not $Open) -or ($Beep -ne 0 -and $line -match 'spoke=True')) { try { [Console]::Beep(660, 70) } catch { } }
[Console]::Out.WriteLine($line)
