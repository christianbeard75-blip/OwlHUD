# Owl Bridge's eyes. Looks at the top-left corner of the game window four times a second and, when OwlHUD has painted
# a strip of coloured squares there, prints what the squares say. It only ever looks at that corner of the game's own
# window: it reads no memory and sends no keys or clicks.
#
#   WOW <process id> <start time>     the game was found
#   NOWOW                             the game is not running
#   CELLS <digits>                    a strip is showing: one digit (0-7) for each square
# The strip comes in two kinds, and both are read: the big bright one (squares of 4 pixels, 200 across) and the small
# dim one (squares of 2 pixels, 600 across, in dark colours). A colour counts as on from a brightness of 24 in 255.
#   ERR <text>                        something went wrong
param([int]$Cols = 200, [int]$Rows = 40, [int]$Cell = 4, [int]$IntervalMs = 250, [switch]$Probe)
$ErrorActionPreference = 'Stop'
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @"
using System;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;

public static class OwlEye {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X, Y; }
  [DllImport("user32.dll")] static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] static extern bool SetProcessDpiAwarenessContext(IntPtr value);
  [DllImport("user32.dll")] static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] static extern bool ClientToScreen(IntPtr h, ref POINT p);
  [DllImport("user32.dll")] static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] static extern bool IsWindow(IntPtr h);

  // the first five squares of every strip: the bytes B7 0A
  const string MAGIC = "55605";
  const int SMALL_COLS = 600, SMALL_ROWS = 30, SMALL_CELL = 2, ON = 24;

  public static void Init() {
    try { if (SetProcessDpiAwarenessContext(new IntPtr(-4))) return; } catch (Exception) { }
    try { SetProcessDPIAware(); } catch (Exception) { }
  }

  public static Process Find() {
    foreach (Process p in Process.GetProcesses()) {
      try {
        string n = p.ProcessName;
        if (!n.StartsWith("Wow", StringComparison.OrdinalIgnoreCase)) continue;
        if (n.IndexOf("Voice", StringComparison.OrdinalIgnoreCase) >= 0 || n.IndexOf("Proxy", StringComparison.OrdinalIgnoreCase) >= 0
          || n.IndexOf("Error", StringComparison.OrdinalIgnoreCase) >= 0 || n.IndexOf("Browser", StringComparison.OrdinalIgnoreCase) >= 0) continue;
        if (p.MainWindowHandle != IntPtr.Zero) return p;
      } catch (Exception) { }
    }
    return null;
  }

  static string StartOf(Process p) {
    try { return p.StartTime.ToFileTimeUtc().ToString(); } catch (Exception) { return "0"; }
  }

  // squares from the top-left of the window's inside, row after row. "" when there is nothing to read.
  static string Read(IntPtr hwnd, int cols, int rows, int cell) {
    RECT r;
    if (IsIconic(hwnd) || !GetClientRect(hwnd, out r)) return "";
    POINT o = new POINT();
    if (!ClientToScreen(hwnd, ref o)) return "";
    cols = Math.Min(cols, r.R / cell);
    rows = Math.Min(rows, r.B / cell);
    if (cols <= 0 || rows <= 0) return "";
    int w = cols * cell, h = rows * cell, mid = cell / 2;
    using (Bitmap bmp = new Bitmap(w, h, PixelFormat.Format32bppArgb)) {
      using (Graphics g = Graphics.FromImage(bmp)) { g.CopyFromScreen(o.X, o.Y, 0, 0, new Size(w, h), CopyPixelOperation.SourceCopy); }
      BitmapData d = bmp.LockBits(new Rectangle(0, 0, w, h), ImageLockMode.ReadOnly, PixelFormat.Format32bppArgb);
      try {
        byte[] px = new byte[Math.Abs(d.Stride) * h];
        Marshal.Copy(d.Scan0, px, 0, px.Length);
        StringBuilder sb = new StringBuilder(cols * rows);
        for (int y = 0; y < rows; y++) {
          int line = (y * cell + mid) * d.Stride;
          for (int x = 0; x < cols; x++) {
            int at = line + (x * cell + mid) * 4;
            int v = (px[at + 2] > ON ? 4 : 0) | (px[at + 1] > ON ? 2 : 0) | (px[at] > ON ? 1 : 0);
            sb.Append((char)('0' + v));
          }
        }
        return sb.ToString();
      } finally { bmp.UnlockBits(d); }
    }
  }

  static void Say(string line) { Console.Out.WriteLine(line); Console.Out.Flush(); }

  public static string ProbeOnce(int cols, int rows, int cell) {
    Process p = Find();
    if (p == null) return "NOWOW";
    RECT r; GetClientRect(p.MainWindowHandle, out r);
    POINT o = new POINT(); ClientToScreen(p.MainWindowHandle, ref o);
    string head = Read(p.MainWindowHandle, 12, 1, cell) + " (small: " + Read(p.MainWindowHandle, 12, 1, SMALL_CELL) + ")";
    string all = Read(p.MainWindowHandle, cols, rows, cell);
    int lit = 0;
    foreach (char c in all) { if (c != '0') lit++; }
    return "WOW " + p.Id + " " + StartOf(p) + " window " + r.R + "x" + r.B + " at " + o.X + "," + o.Y + " first squares " + head + " read " + all.Length + " squares, " + lit + " not black";
  }

  public static void Run(int cols, int rows, int cell, int intervalMs) {
    Process game = null;
    string state = "", last = "";
    DateTime lastAt = DateTime.MinValue;
    while (true) {
      try {
        if (game == null || game.HasExited || !IsWindow(game.MainWindowHandle)) {
          game = Find();
          if (game == null) {
            if (state != "NOWOW") { state = "NOWOW"; Say("NOWOW"); }
            last = "";
            Thread.Sleep(2000);
            continue;
          }
        }
        string tag = "WOW " + game.Id + " " + StartOf(game);
        if (state != tag) { state = tag; Say(tag); }
        // a quick look at the first few squares; the whole strip is only read when they say a strip is there
        string head = Read(game.MainWindowHandle, 5, 1, SMALL_CELL);
        bool small = head == MAGIC;
        if (!small) head = Read(game.MainWindowHandle, 5, 1, cell);
        if (head == MAGIC) {
          string cells = small ? Read(game.MainWindowHandle, SMALL_COLS, SMALL_ROWS, SMALL_CELL) : Read(game.MainWindowHandle, cols, rows, cell);
          if (cells.StartsWith(MAGIC) && (cells != last || (DateTime.UtcNow - lastAt).TotalSeconds > 2)) {
            last = cells; lastAt = DateTime.UtcNow;
            Say("CELLS " + cells);
          }
        } else { last = ""; }
      } catch (Exception e) {
        Say("ERR " + e.Message.Replace("\r", " ").Replace("\n", " "));
        game = null;
        Thread.Sleep(1000);
      }
      Thread.Sleep(intervalMs);
    }
  }
}
"@
[OwlEye]::Init()
if ($Probe) { [Console]::Out.WriteLine([OwlEye]::ProbeOnce($Cols, $Rows, $Cell)); exit 0 }
[OwlEye]::Run($Cols, $Rows, $Cell, $IntervalMs)
