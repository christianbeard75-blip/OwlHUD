# Owl Bridge's eyes, for when you ask the owl to look: saves one picture of the game window (and only the game window)
# as a JPEG, shrunk so it is quick to read. The bridge deletes it as soon as the owl has looked.
param([Parameter(Mandatory = $true)][string]$Out, [int]$MaxSide = 1568)
$ErrorActionPreference = 'Stop'
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @"
using System;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;

public static class OwlLook {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X, Y; }
  [DllImport("user32.dll")] static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] static extern bool SetProcessDpiAwarenessContext(IntPtr value);
  [DllImport("user32.dll")] static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] static extern bool ClientToScreen(IntPtr h, ref POINT p);
  [DllImport("user32.dll")] static extern bool IsIconic(IntPtr h);

  public static string Shoot(string file, int maxSide) {
    try { if (!SetProcessDpiAwarenessContext(new IntPtr(-4))) SetProcessDPIAware(); } catch (Exception) { try { SetProcessDPIAware(); } catch (Exception) { } }
    Process game = null;
    foreach (Process p in Process.GetProcesses()) {
      try {
        string n = p.ProcessName;
        if (!n.StartsWith("Wow", StringComparison.OrdinalIgnoreCase)) continue;
        if (n.IndexOf("Voice", StringComparison.OrdinalIgnoreCase) >= 0 || n.IndexOf("Proxy", StringComparison.OrdinalIgnoreCase) >= 0
          || n.IndexOf("Error", StringComparison.OrdinalIgnoreCase) >= 0 || n.IndexOf("Browser", StringComparison.OrdinalIgnoreCase) >= 0) continue;
        if (p.MainWindowHandle != IntPtr.Zero) { game = p; break; }
      } catch (Exception) { }
    }
    if (game == null) return "NOWOW";
    IntPtr h = game.MainWindowHandle;
    RECT r;
    if (IsIconic(h) || !GetClientRect(h, out r) || r.R < 100 || r.B < 100) return "HIDDEN";
    POINT o = new POINT();
    ClientToScreen(h, ref o);
    double scale = Math.Min(1.0, (double)maxSide / Math.Max(r.R, r.B));
    int w = Math.Max(1, (int)(r.R * scale)), hh = Math.Max(1, (int)(r.B * scale));
    using (Bitmap full = new Bitmap(r.R, r.B, PixelFormat.Format32bppArgb)) {
      using (Graphics g = Graphics.FromImage(full)) { g.CopyFromScreen(o.X, o.Y, 0, 0, new Size(r.R, r.B), CopyPixelOperation.SourceCopy); }
      using (Bitmap small = new Bitmap(w, hh, PixelFormat.Format24bppRgb)) {
        using (Graphics g = Graphics.FromImage(small)) { g.InterpolationMode = InterpolationMode.HighQualityBicubic; g.DrawImage(full, 0, 0, w, hh); }
        ImageCodecInfo jpeg = null;
        foreach (ImageCodecInfo c in ImageCodecInfo.GetImageEncoders()) if (c.MimeType == "image/jpeg") jpeg = c;
        EncoderParameters ep = new EncoderParameters(1);
        ep.Param[0] = new EncoderParameter(System.Drawing.Imaging.Encoder.Quality, 82L);
        small.Save(file, jpeg, ep);
      }
    }
    return "DONE " + w + "x" + hh;
  }
}
"@
[Console]::Out.WriteLine([OwlLook]::Shoot($Out, $MaxSide))
